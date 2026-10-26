"""カメラの位置合わせのテスト: カメラの位置をわざとずらした合成画像から、その位置を求め直せるか."""

import numpy as np
import pytest
from boccia_perception.calibration import (camera_link_from_optical_pose, find_markers,
                                           make_marker_image, marker_pose_in_base, pose_matrix,
                                           solve_camera, to_xyz_rpy)
from boccia_sim.render import CAMERA_LINK_FROM_OPTICAL, Camera, RenderMarker, render

CAMERA = Camera(640, 480, 615.0, 615.0, 320.0, 240.0)
K = np.array([[615.0, 0, 320.0], [0, 615.0, 240.0], [0, 0, 1]])
DICTIONARY = 'DICT_4X4_50'
MARKER_SIZE = 0.08          # 黒い四角の一辺 (calibration_marker.yaml と同じ)
MARKER_PX, MARGIN_PX = 200, 50
# calibration_marker.yaml と同じ置き方 (番号, x, y, yaw)
LAYOUT = [(0, 0.20, 0.20, 0.0), (1, 0.20, -0.20, 0.0), (2, 0.50, 0.20, 0.0), (3, 0.50, -0.20, 0.0)]


def rpy_matrix(roll, pitch, yaw):
    cr, sr, cp, sp, cy, sy = np.cos(roll), np.sin(roll), np.cos(pitch), np.sin(pitch), np.cos(yaw), np.sin(yaw)
    rz = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])
    ry = np.array([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]])
    rx = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
    return rz @ ry @ rx


def calibrate(true_xyz, true_rpy, layout=LAYOUT, noise=0.0, seed=0):
    base_from_link = pose_matrix(rpy_matrix(*true_rpy), true_xyz)
    base_from_optical = base_from_link @ pose_matrix(CAMERA_LINK_FROM_OPTICAL, np.zeros(3))
    total = MARKER_SIZE * (MARKER_PX + 2 * MARGIN_PX) / MARKER_PX   # 余白も含めた大きさ
    drawn = [RenderMarker(make_marker_image(DICTIONARY, i, MARKER_PX, MARGIN_PX), (x, y), total, yaw)
             for i, x, y, yaw in layout]
    color, _ = render(CAMERA, base_from_optical, [], markers=drawn,
                      color_noise_std=noise, rng=np.random.default_rng(seed))
    markers = {i: marker_pose_in_base(x, y, 0.0, yaw) for i, x, y, yaw in layout}
    found, used = solve_camera(find_markers(color, DICTIONARY), markers, MARKER_SIZE, K, np.zeros(5))
    assert found is not None, f'マーカーが足りない (使えたのは {used} 枚)'
    assert used == len(layout)
    return camera_link_from_optical_pose(found), base_from_link


def errors(found, truth):
    distance = np.linalg.norm(found[:3, 3] - truth[:3, 3])
    angle = np.arccos(np.clip((np.trace(found[:3, :3].T @ truth[:3, :3]) - 1) / 2, -1, 1))
    return distance, np.degrees(angle)


def court_error(found, truth, height=0.03):
    """コートの上 (ボールの中心の高さ) の点を、本当のカメラで撮った画素から、求めたカメラで逆に戻したときのずれ [m].

    カメラの「少し傾いている」と「少しずれている」は画像では見分けにくく、位置・向きそれぞれには
    数 mm・0.3° ほど誤差が残るが、両方が打ち消し合うので、ボールの位置の誤差はずっと小さい.
    """
    link_from_optical = pose_matrix(CAMERA_LINK_FROM_OPTICAL, np.zeros(3))
    found_optical, true_optical = found @ link_from_optical, truth @ link_from_optical
    worst = 0.0
    for x in np.linspace(0.15, 0.55, 5):
        for y in np.linspace(-0.25, 0.25, 5):
            q = np.linalg.inv(true_optical) @ np.array([x, y, height, 1.0])
            ray = found_optical[:3, :3] @ (q[:3] / q[2])        # 同じ画素を通る視線 (求めたカメラ)
            origin = found_optical[:3, 3]
            hit = origin + ray * (height - origin[2]) / ray[2]
            worst = max(worst, float(np.linalg.norm(hit - [x, y, height])))
    return worst


@pytest.mark.parametrize('xyz, rpy', [
    ((0.35, 0.0, 0.80), (0.0, 1.5708, 0.0)),          # camera_extrinsics.yaml の仮の値 (真下向き)
    ((0.37, 0.02, 0.78), (0.03, 1.50, 0.05)),         # 少しずれて傾いている
    ((0.30, -0.05, 0.85), (-0.04, 1.45, -0.08)),
])
def test_recovers_camera_position(xyz, rpy):
    found, truth = calibrate(xyz, rpy)
    distance, angle = errors(found, truth)
    assert distance < 0.01 and angle < 0.6                               # カメラ自体: 1 cm・0.6° 以内
    assert court_error(found, truth) < 0.002                             # コート上の位置: 2 mm 以内


def test_rotated_markers_and_noise():
    layout = [(0, 0.22, 0.18, 0.6), (1, 0.18, -0.21, -0.3), (2, 0.48, 0.19, 1.2), (3, 0.52, -0.17, 0.0)]
    found, truth = calibrate((0.36, 0.01, 0.79), (0.02, 1.52, 0.03), layout, noise=3.0)
    distance, angle = errors(found, truth)
    assert distance < 0.01 and angle < 0.6
    assert court_error(found, truth) < 0.002


def test_two_markers_are_enough():
    found, truth = calibrate((0.35, 0.0, 0.80), (0.0, 1.50, 0.0), LAYOUT[:2])
    assert court_error(found, truth) < 0.005


def test_one_marker_is_not_used():
    color, _ = render(CAMERA, pose_matrix(rpy_matrix(0, 1.5708, 0) @ CAMERA_LINK_FROM_OPTICAL, (0.35, 0, 0.8)),
                      [], markers=[RenderMarker(make_marker_image(DICTIONARY, 0, MARKER_PX, MARGIN_PX),
                                                (0.35, 0.0), 0.12, 0.0)])
    found, used = solve_camera(find_markers(color, DICTIONARY), {0: marker_pose_in_base(0.35, 0, 0, 0)},
                               MARKER_SIZE, K, np.zeros(5))
    assert found is None and used == 1


def test_to_xyz_rpy_round_trip():
    pose = pose_matrix(rpy_matrix(0.03, 1.50, 0.05), (0.37, 0.02, 0.78))
    xyz, rpy = to_xyz_rpy(pose)
    assert np.allclose(xyz, (0.37, 0.02, 0.78)) and np.allclose(rpy, (0.03, 1.50, 0.05), atol=1e-9)


def test_to_xyz_rpy_prefers_small_roll_yaw():
    # pitch が 90° を少し越えると、そのままだと roll・yaw が ±180° 近くになる
    pose = pose_matrix(rpy_matrix(-0.17, 1.578, -0.16), (0.35, 0.0, 0.80))
    _, rpy = to_xyz_rpy(pose)
    assert np.allclose(rpy, (-0.17, 1.578, -0.16), atol=1e-9)
    assert np.allclose(pose_matrix(rpy_matrix(*rpy), (0, 0, 0))[:3, :3], pose[:3, :3])


def test_no_marker_found():
    color, _ = render(CAMERA, pose_matrix(np.eye(3), (0, 0, 1.0)), [])
    assert find_markers(color, DICTIONARY) == {}
