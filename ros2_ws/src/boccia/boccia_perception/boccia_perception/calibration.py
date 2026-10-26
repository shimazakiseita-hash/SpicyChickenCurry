"""固定カメラの位置合わせ (キャリブレーション) の計算 (ROS に依存しない関数だけを置く).

台の上の決まった位置に AR マーカー (ArUco) を何枚か置き、カメラで撮る.
  1. OpenCV でマーカーの角を見つける (画素より細かく合わせる)
  2. 角の base_link での位置は分かっているので、solvePnP で「base_link から見たカメラの位置・向き」を求める
     (何枚かのマーカーの角をまとめて使う. 1 枚だけだと向きの誤差が大きく、真上から見ると解が反転する)
  3. それを camera_link (RealSense 本体) の位置に直すと、camera_extrinsics.yaml に書く値になる

注意: カメラの「少し傾いている」と「少しずれている」は画像では見分けにくいので、
カメラ自体の位置・向きには数 mm・0.3° ほど誤差が残る. ただし両方が打ち消し合うので、
コートの上のボールの位置の誤差は 1 mm 以下になる (test/test_calibration.py の court_error).

座標系:
  マーカー: 中心が原点、+x が画像の右、+y が画像の上、+z が台から上向き
  optical (カメラ): z 前・x 右・y 下 (RealSense の camera_color_optical_frame)
"""

import cv2
import numpy as np
import yaml

# camera_link から見た optical の向き (boccia_sim.render と同じ. RealSense の決まり)
CAMERA_LINK_FROM_OPTICAL = np.array([[0.0, 0.0, 1.0],
                                     [-1.0, 0.0, 0.0],
                                     [0.0, -1.0, 0.0]])


def aruco_dictionary(name: str):
    return cv2.aruco.getPredefinedDictionary(getattr(cv2.aruco, name))


def make_marker_image(dictionary: str, marker_id: int, marker_px: int, margin_px: int) -> np.ndarray:
    """印刷用のマーカー画像 (白黒). まわりに白い余白 margin_px を付ける (余白が無いと見つけにくい)."""
    marker = cv2.aruco.generateImageMarker(aruco_dictionary(dictionary), marker_id, marker_px)
    return cv2.copyMakeBorder(marker, margin_px, margin_px, margin_px, margin_px,
                              cv2.BORDER_CONSTANT, value=255)


def pose_matrix(rotation: np.ndarray, translation) -> np.ndarray:
    m = np.eye(4)
    m[:3, :3] = rotation
    m[:3, 3] = translation
    return m


def rot_z(yaw: float) -> np.ndarray:
    c, s = np.cos(yaw), np.sin(yaw)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def marker_pose_in_base(x: float, y: float, z: float, yaw: float) -> np.ndarray:
    """台の上に平らに置いたマーカーの位置・向き (base_link から見た 4×4)."""
    return pose_matrix(rot_z(yaw), [x, y, z])


def marker_corners_in_base(pose: np.ndarray, size: float) -> np.ndarray:
    """マーカーの 4 つの角の位置 (base_link). ArUco の角の順番 (左上・右上・右下・左下) に合わせる.

    size: 黒い四角の一辺の長さ [m] (白い余白は含めない).
    """
    h = size / 2
    local = np.array([[-h, h, 0.0, 1.0], [h, h, 0.0, 1.0], [h, -h, 0.0, 1.0], [-h, -h, 0.0, 1.0]])
    return (pose @ local.T).T[:, :3]


def find_markers(color_image: np.ndarray, dictionary: str) -> dict[int, np.ndarray]:
    """画像の中のマーカーを見つける. {番号: 4 つの角の画素位置 (4×2)}. 角は画素より細かく合わせる."""
    gray = cv2.cvtColor(color_image, cv2.COLOR_BGR2GRAY)
    params = cv2.aruco.DetectorParameters()
    params.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
    detector = cv2.aruco.ArucoDetector(aruco_dictionary(dictionary), params)
    corners, ids, _ = detector.detectMarkers(gray)
    if ids is None:
        return {}
    return {int(i): c.reshape(4, 2).astype(np.float64) for i, c in zip(ids.flatten(), corners)}


def solve_camera(found: dict[int, np.ndarray], markers: dict[int, np.ndarray], marker_size: float,
                 camera_matrix: np.ndarray, dist_coeffs: np.ndarray):
    """見つかったマーカーの角 (画像) と、置いた位置 (base_link) から、base_link から見た optical の位置・向き.

    markers: {番号: base_link から見たマーカーの位置・向き (4×4)}. 使えたマーカーの数も返す.
    マーカー 1 枚 (角 4 点) だと向きの誤差が大きく、真上から見ると解が反転することもあるので、
    広く離して置いた何枚かの角をまとめて使う.
    """
    ids = [i for i in found if i in markers]
    if len(ids) < 2:
        return None, len(ids)
    object_points = np.vstack([marker_corners_in_base(markers[i], marker_size) for i in ids])
    image_points = np.vstack([found[i] for i in ids])
    ok, rvec, tvec = cv2.solvePnP(object_points, image_points, camera_matrix, dist_coeffs,
                                  flags=cv2.SOLVEPNP_SQPNP)
    if not ok:
        return None, len(ids)
    rotation, _ = cv2.Rodrigues(rvec)
    optical_from_base = pose_matrix(rotation, tvec.flatten())
    return np.linalg.inv(optical_from_base), len(ids)


def reprojection_error(found: dict[int, np.ndarray], markers: dict[int, np.ndarray], marker_size: float,
                       base_from_optical: np.ndarray, camera_matrix: np.ndarray,
                       dist_coeffs: np.ndarray) -> float:
    """求めたカメラの位置で角を画像に写し直したときの、見つけた角とのずれ (二乗平均, 画素).

    1 画素くらいまでなら正常. 大きいときは、マーカーを置いた位置や size の値がまちがっている.
    """
    ids = [i for i in found if i in markers]
    object_points = np.vstack([marker_corners_in_base(markers[i], marker_size) for i in ids])
    image_points = np.vstack([found[i] for i in ids])
    optical_from_base = np.linalg.inv(base_from_optical)
    rvec, _ = cv2.Rodrigues(optical_from_base[:3, :3])
    projected, _ = cv2.projectPoints(object_points, rvec, optical_from_base[:3, 3], camera_matrix, dist_coeffs)
    return float(np.sqrt(np.mean(np.sum((projected.reshape(-1, 2) - image_points) ** 2, axis=1))))


def load_marker_config(path: str):
    """calibration_marker.yaml を読む. (辞書の名前, 一辺 [m], {番号: base_link から見た位置・向き})."""
    with open(path) as f:
        cfg = yaml.safe_load(f)
    markers = {int(m['id']): marker_pose_in_base(m['x'], m['y'], m.get('z', 0.0), m.get('yaw', 0.0))
               for m in cfg['markers']}
    return cfg['dictionary'], float(cfg['size']), markers


def camera_link_from_optical_pose(base_from_optical: np.ndarray) -> np.ndarray:
    """base_link から見た optical の位置・向き → base_link から見た camera_link の位置・向き."""
    return base_from_optical @ np.linalg.inv(pose_matrix(CAMERA_LINK_FROM_OPTICAL, np.zeros(3)))


def to_xyz_rpy(pose: np.ndarray):
    """4×4 → (x, y, z), (roll, pitch, yaw). static_transform_publisher と同じ決まり (R = Rz Ry Rx).

    同じ向きを表す (roll, pitch, yaw) は 2 通りある ((roll+π, π-pitch, yaw+π) も同じ).
    真下を向いたカメラ (pitch ≒ 90°) だと片方は roll・yaw が ±180° 近くになって読みにくいので、
    roll と yaw が小さい方を選ぶ.
    """
    r = pose[:3, :3]
    pitch = float(np.arcsin(np.clip(-r[2, 0], -1.0, 1.0)))
    if abs(np.cos(pitch)) > 1e-6:
        roll = float(np.arctan2(r[2, 1], r[2, 2]))
        yaw = float(np.arctan2(r[1, 0], r[0, 0]))
        wrap = lambda a: float((a + np.pi) % (2 * np.pi) - np.pi)  # noqa: E731
        other = (wrap(roll + np.pi), float(np.pi - pitch if pitch > 0 else -np.pi - pitch), wrap(yaw + np.pi))
        if abs(other[0]) + abs(other[2]) < abs(roll) + abs(yaw):
            roll, pitch, yaw = other
    else:   # pitch が ±90° ちょうど: roll と yaw が区別できないので roll = 0 とする
        roll = 0.0
        yaw = float(np.arctan2(-r[0, 1], r[1, 1]))
    return tuple(float(v) for v in pose[:3, 3]), (roll, pitch, yaw)


def average_poses(poses: list[np.ndarray]) -> np.ndarray:
    """何枚かの画像で求めた位置・向きの平均 (位置は平均、向きは回転行列の平均を直交行列に戻す)."""
    t = np.mean([p[:3, 3] for p in poses], axis=0)
    u, _, vt = np.linalg.svd(np.mean([p[:3, :3] for p in poses], axis=0))
    r = u @ vt
    if np.linalg.det(r) < 0:
        u[:, -1] *= -1
        r = u @ vt
    return pose_matrix(r, t)
