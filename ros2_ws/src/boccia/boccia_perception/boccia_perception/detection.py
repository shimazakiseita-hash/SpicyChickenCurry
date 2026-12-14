"""ボール検出の中身 (ROS に依存しない関数だけを置く).

ROS ノード (ball_detector_node.py) から呼ばれる. ROS を起動しなくても、
保存した画像や合成画像 (boccia_sim.render) でこの関数だけを試せる.

流れ:
  1. find_blobs:     色 (HSV) の範囲でボールの候補 (画像上の円) を探す
  2. surface_depth:  候補の中心付近の深度 [m] を測る (ボールの表面までの距離)
  3. ball_center:    深度とカメラの内部パラメータから、ボールの中心の 3 次元位置 (カメラ座標系) を出す

手首のカメラのように近くから見ると、深度が測れないことが多い (D415 は 0.3 m より近いと読めない).
そのときは 2, 3 の代わりに ball_on_plane を使う. ボールは必ず台の上にあるので、視線とボールの中心の
高さの平面との交点が、ボールの中心になる.
"""

from dataclasses import dataclass

import cv2
import numpy as np


@dataclass
class Blob:
    """画像上で見つかったボール候補."""

    kind: str          # 'jack' / 'red' / 'blue'
    u: float           # 中心の画素位置 (横)
    v: float           # 中心の画素位置 (縦)
    radius_px: float   # 画像上の半径
    score: float       # 円らしさ 0〜1 (領域の面積 / 外接円の面積)


def find_blobs(bgr_image: np.ndarray, hsv_ranges: dict, min_radius_px: float,
               max_radius_px: float, min_score: float = 0.6) -> list[Blob]:
    """色の範囲でボール候補を探す.

    hsv_ranges: {'jack': [(low, high)], 'red': [(low, high), (low2, high2)], 'blue': [...]}
                (赤は色相が 0 付近と 179 付近にまたがるので 2 つの範囲の OR にする)
    """
    hsv = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2HSV)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    blobs = []
    for kind, ranges in hsv_ranges.items():
        mask = np.zeros(hsv.shape[:2], np.uint8)
        for low, high in ranges:
            mask |= cv2.inRange(hsv, np.array(low, np.uint8), np.array(high, np.uint8))
        # 小さなノイズを消し (OPEN)、ボールの中の小さな穴を埋める (CLOSE)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            (u, v), radius = cv2.minEnclosingCircle(contour)
            score = cv2.contourArea(contour) / (np.pi * radius * radius)
            #変更前
            #if score >= min_score and min_radius_px <= radius <= max_radius_px:
            #変更後
            if score >= min_score and check_circularity(contour) and min_radius_px <= radius <= max_radius_px:
                blobs.append(Blob(kind, float(u), float(v), float(radius), float(min(score, 1.0))))
            else:
                # 円らしくない: 同じ色のボールがくっついて 1 つの領域になっているかもしれないので、分けてみる
                blobs += split_touching(mask, contour, kind, min_radius_px, max_radius_px)
    return blobs


def split_touching(mask: np.ndarray, contour, kind: str, min_radius_px: float,
                   max_radius_px: float) -> list[Blob]:
    """くっついた円をいくつかの円に分ける (距離変換を使う).

    領域の各画素について「領域の外までの距離」を計算すると、円の中心で一番大きくなり (= 半径)、
    円が 2 つくっついていれば山が 2 つできる. 半径くらいの高さの山を、それぞれ 1 個のボールとみなす.
    """
    region = np.zeros_like(mask)
    cv2.drawContours(region, [contour], -1, 255, cv2.FILLED)
    region &= mask
    dist = cv2.distanceTransform(region, cv2.DIST_L2, 5)
    top = float(dist.max())
    if not min_radius_px <= top <= max_radius_px:
        return []
    # 近くで一番高い点 (山の頂上) で、高さが一番高い山の 8 割以上のもの
    size = max(3, int(top) | 1)
    local_max = dist == cv2.dilate(dist, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size)))
    peaks = (local_max & (dist >= 0.8 * top)).astype(np.uint8)
    count, _, _, centers = cv2.connectedComponentsWithStats(peaks)
    blobs = []
    for u, v in centers[1:]:   # 0 番は背景
        radius = float(dist[int(round(v)), int(round(u))])
        if min_radius_px <= radius <= max_radius_px:
            blobs.append(Blob(kind, float(u), float(v), radius, 0.8))   # 分けたものは確からしさを下げる
    return blobs


def surface_depth(depth_image: np.ndarray, u: float, v: float, radius_px: float,
                  depth_scale: float = 0.001) -> float | None:
    """ボール中心付近の深度 [m] (カメラからボールの表面までの z 方向の距離). 取れなければ None.

    中心 1 画素だけだと穴 (0) やノイズに弱いので、半径の半分の円の中の、
    0 以外の値の中央値を使う. RealSense の深度画像は 16bit 整数 [mm] なので depth_scale=0.001.
    Gazebo の深度画像は小数 [m] (32FC1) なので depth_scale=1.0.
    """
    h, w = depth_image.shape[:2]
    r = max(1, int(radius_px / 2))
    u0, v0 = int(round(u)), int(round(v))
    ys, xs = np.ogrid[max(0, v0 - r):min(h, v0 + r + 1), max(0, u0 - r):min(w, u0 + r + 1)]
    inside = (xs - u0) ** 2 + (ys - v0) ** 2 <= r * r
    values = depth_image[max(0, v0 - r):min(h, v0 + r + 1), max(0, u0 - r):min(w, u0 + r + 1)][inside]
    values = values[np.isfinite(values) & (values > 0)]   # 0・NaN・inf は測れなかった画素
    if values.size == 0:
        return None
    return float(np.median(values)) * depth_scale


def ball_on_plane(u: float, v: float, plane_z: float, fx: float, fy: float, cx: float, cy: float,
                  rotation: np.ndarray, camera_position: np.ndarray) -> np.ndarray | None:
    """画素 (u, v) を通る視線と、高さ plane_z の水平面の交点 (base_link) [m].

    rotation, camera_position: base_link から見たカメラ (optical) の向き (3×3) と位置.
    視線が平面に向かっていなければ None.
    """
    direction = rotation @ np.array([(u - cx) / fx, (v - cy) / fy, 1.0])
    if direction[2] >= -1e-6:
        return None
    return camera_position + direction * (plane_z - camera_position[2]) / direction[2]


def expected_radius_px(ball_position: np.ndarray, radius: float, fx: float,
                       camera_position: np.ndarray) -> float:
    """位置 ball_position にある半径 radius のボールが、画像の上で何画素の半径に見えるか."""
    return float(fx * radius / np.linalg.norm(ball_position - camera_position))


def ball_center(u: float, v: float, depth: float, radius: float,
                fx: float, fy: float, cx: float, cy: float) -> np.ndarray:
    """ボールの中心の位置 (カメラの optical 座標系: z 前・x 右・y 下) [m].

    画素 (u, v) を通る視線は、ボールの中心を通る. 深度 depth はその視線上の表面までの z の距離なので、
    視線に沿って表面まで進み、さらに半径 radius だけ奥へ進んだ点が中心になる.
    """
    ray = np.array([(u - cx) / fx, (v - cy) / fy, 1.0])   # z 成分が 1
    unit = ray / np.linalg.norm(ray)
    surface_distance = depth / unit[2]                       # 視線に沿った、表面までの距離
    return unit * (surface_distance + radius)

# detection.py に追加する真円度チェック関数
def check_circularity(contour, min_circ: float = 0.65) -> bool:
    area = cv2.contourArea(contour)
    perim = cv2.arcLength(contour, True)
    return perim > 0 and (4.0 * np.pi * area / (perim * perim)) >= min_circ

# detection.py に追加する実測直径の計算関数
def estimate_diameter(radius_px: float, surface_d: float, ball_r: float, fx: float) -> float:
    center_dist = surface_d + ball_r
    return float(2.0 * radius_px * center_dist / fx)

