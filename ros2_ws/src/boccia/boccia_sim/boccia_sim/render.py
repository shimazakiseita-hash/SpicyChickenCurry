"""カメラ画像と深度画像を、ボールの位置から計算で作る (ROS に依存しない. テストからも使う).

各画素の視線 (カメラの中心からその画素へ向かう直線) と、
台の面 (高さ surface_z の平面) ・ボール (球) との交点を計算して、一番手前の物の色と距離を入れる.

座標系:
  optical 座標系 (RealSense の camera_color_optical_frame と同じ): z が前 (レンズの向き)、x が右、y が下.
  視線の方向を (x, y, 1) の形 (z 成分 = 1) で表すので、交点までの係数 t がそのまま深度 (z の距離) になる.
"""

from dataclasses import dataclass

import numpy as np

# 色 (OpenCV と同じ BGR, 0〜255). 検出ノードの HSV の範囲と合うようにしてある
BALL_COLORS = {'jack': (235, 235, 235), 'red': (40, 40, 200), 'blue': (200, 90, 30)}
TABLE_COLOR = (120, 120, 120)   # 台: 灰色 (彩度 0. ジャックの白とは明るさで区別できる)
COURT_COLOR = (70, 130, 70)     # コート: 緑 (赤・青とは色相で区別できる)


@dataclass
class Camera:
    width: int
    height: int
    fx: float
    fy: float
    cx: float
    cy: float


@dataclass
class RenderMarker:
    """台の上に置いた平らな画像 (AR マーカーなど). 白黒の画像を、台の面に貼ったように描く."""

    image: np.ndarray   # 白黒の画像 (uint8, 正方形). 上 = マーカーの +y、右 = +x
    center: tuple       # 中心の位置 (x, y) [m] (base_link)
    size: float         # 一辺の長さ [m] (画像の端から端まで)
    yaw: float = 0.0    # 向き [rad] (マーカーの +x が base_link の x 軸から何度回っているか)


@dataclass
class RenderBall:
    kind: str           # 'jack' / 'red' / 'blue'
    center: np.ndarray  # base_link 座標 [m]
    radius: float


def render(camera: Camera, optical_to_base: np.ndarray, balls: list[RenderBall],
           surface_z: float = 0.0, court_rect=None, depth_noise_std: float = 0.0,
           color_noise_std: float = 0.0, rng=None, markers: list[RenderMarker] = ()):
    """カラー画像 (H×W×3, uint8, BGR) と深度画像 (H×W, uint16, mm) を返す.

    optical_to_base: optical 座標系 → base_link の 4×4 変換行列
    court_rect:      コートの範囲 (x_min, x_max, y_min, y_max) [m]. この中は緑、外は灰色
    markers:         台の上に貼る画像 (AR マーカーなど)
    """
    rng = rng or np.random.default_rng()
    u, v = np.meshgrid(np.arange(camera.width), np.arange(camera.height))
    rays = np.stack([(u - camera.cx) / camera.fx, (v - camera.cy) / camera.fy,
                     np.ones_like(u, dtype=float)], axis=-1)              # optical, z = 1
    rot, origin = optical_to_base[:3, :3], optical_to_base[:3, 3]
    dirs = rays @ rot.T                                                    # base_link の向き

    depth = np.full(u.shape, np.inf)
    color = np.zeros(u.shape + (3,))

    # 台の面
    with np.errstate(divide='ignore', invalid='ignore'):
        t_plane = (surface_z - origin[2]) / dirs[..., 2]
    hit = t_plane > 0
    depth[hit] = t_plane[hit]
    color[hit] = TABLE_COLOR
    if court_rect is not None:
        p = origin + dirs * t_plane[..., None]
        x0, x1, y0, y1 = court_rect
        inside = hit & (p[..., 0] >= x0) & (p[..., 0] <= x1) & (p[..., 1] >= y0) & (p[..., 1] <= y1)
        color[inside] = COURT_COLOR
    for marker in markers:
        p = origin + dirs * t_plane[..., None]
        c, s_ = np.cos(marker.yaw), np.sin(marker.yaw)
        dx, dy = p[..., 0] - marker.center[0], p[..., 1] - marker.center[1]
        mx, my = c * dx + s_ * dy, -s_ * dx + c * dy           # マーカーの座標系での位置 [m]
        half = marker.size / 2
        on = hit & (np.abs(mx) < half) & (np.abs(my) < half)
        n = marker.image.shape[0]
        col = np.clip(((mx[on] + half) / marker.size * n).astype(int), 0, n - 1)
        row = np.clip(((half - my[on]) / marker.size * n).astype(int), 0, n - 1)
        color[on] = marker.image[row, col][:, None].astype(float)

    # ボール (球). |origin + t dir - c|^2 = r^2 の小さい方の解
    for ball in balls:
        oc = origin - ball.center
        a = np.einsum('ijk,ijk->ij', dirs, dirs)
        b = 2 * dirs @ oc
        c = oc @ oc - ball.radius ** 2
        disc = b * b - 4 * a * c
        valid = disc >= 0
        t = np.full(u.shape, np.inf)
        t[valid] = (-b[valid] - np.sqrt(disc[valid])) / (2 * a[valid])
        nearer = valid & (t > 0) & (t < depth)
        depth[nearer] = t[nearer]
        # 上から照らしたような明るさ (上向きの面ほど明るい). 白いジャックが暗くなりすぎない程度
        normal_z = (origin[2] + dirs[nearer, 2] * t[nearer] - ball.center[2]) / ball.radius
        shade = 0.8 + 0.2 * np.clip(normal_z, 0, 1)
        color[nearer] = np.array(BALL_COLORS[ball.kind]) * shade[:, None]

    if color_noise_std > 0:
        color += rng.normal(0, color_noise_std, color.shape)
    depth_m = depth.copy()
    finite = np.isfinite(depth_m)
    if depth_noise_std > 0:
        depth_m[finite] += rng.normal(0, depth_noise_std, finite.sum())
    depth_mm = np.where(finite, np.clip(depth_m * 1000.0, 0, 65535), 0).astype(np.uint16)
    return np.clip(color, 0, 255).astype(np.uint8), depth_mm


# camera_link (x 前・y 左・z 上) から見た optical 座標系 (z 前・x 右・y 下) の向き (RealSense と同じ).
# 行列としては「optical の向きを camera_link の向きに直す」回転. 四元数 (x, y, z, w) では下の値
CAMERA_LINK_FROM_OPTICAL = np.array([[0.0, 0.0, 1.0],
                                     [-1.0, 0.0, 0.0],
                                     [0.0, -1.0, 0.0]])
CAMERA_LINK_FROM_OPTICAL_QUAT = (-0.5, 0.5, -0.5, 0.5)
