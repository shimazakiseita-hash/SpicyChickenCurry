"""検出のテスト: 合成画像 (boccia_sim.render) を作り、検出 → 3 次元位置を求め、正解と比べる.

ROS を起動せずに動く. カメラの位置は camera_extrinsics.yaml の仮の値と同じ
(コートの上方 0.8 m から真下を見下ろす).
"""

import numpy as np
import pytest
from boccia_perception import detection
from boccia_perception.detection import (bump_height, ball_center, ball_on_plane, expected_radius_px, find_blobs,
                                         surface_depth)
from boccia_sim.render import CAMERA_LINK_FROM_OPTICAL, Camera, RenderBall, render

CAMERA = Camera(640, 480, 615.0, 615.0, 320.0, 240.0)
# ball_detector.yaml と同じ色の範囲
HSV_RANGES = {
    'jack': [([0, 0, 140], [179, 40, 255])],
    'red': [([0, 120, 70], [10, 255, 255]), ([170, 120, 70], [179, 255, 255])],
    'blue': [([100, 120, 50], [130, 255, 255])],
}
RADIUS = 0.03


def optical_to_base():
    pitch = 1.5708   # camera_extrinsics.yaml: base_link → camera_link は x 0.35, z 0.80, pitch +90°
    rot_y = np.array([[np.cos(pitch), 0, np.sin(pitch)], [0, 1, 0], [-np.sin(pitch), 0, np.cos(pitch)]])
    m = np.eye(4)
    m[:3, :3] = rot_y @ CAMERA_LINK_FROM_OPTICAL
    m[:3, 3] = [0.35, 0.0, 0.80]
    return m


def detect(balls, depth_noise=0.0, color_noise=0.0, seed=0):
    tf = optical_to_base()
    color, depth = render(CAMERA, tf, balls, court_rect=(0.15, 0.55, -0.25, 0.25),
                          depth_noise_std=depth_noise, color_noise_std=color_noise,
                          rng=np.random.default_rng(seed))
    found = []
    for blob in find_blobs(color, HSV_RANGES, 5.0, 80.0):
        d = surface_depth(depth, blob.u, blob.v, blob.radius_px)
        p = ball_center(blob.u, blob.v, d, RADIUS, CAMERA.fx, CAMERA.fy, CAMERA.cx, CAMERA.cy)
        found.append((blob.kind, (tf @ np.append(p, 1.0))[:3]))
    return found


def scenario():
    return [RenderBall('jack', np.array([0.40, 0.05, 0.03]), RADIUS),
            RenderBall('red', np.array([0.25, -0.12, 0.03]), RADIUS),
            RenderBall('red', np.array([0.22, 0.00, 0.03]), RADIUS),
            RenderBall('blue', np.array([0.27, 0.13, 0.03]), RADIUS)]


def match_errors(truth, found):
    """種類が同じで一番近い検出結果との距離 [m] の一覧 (見つからなければ inf)."""
    errors = []
    for ball in truth:
        cands = [np.linalg.norm(p - ball.center) for kind, p in found if kind == ball.kind]
        errors.append(min(cands) if cands else np.inf)
    return errors


def test_all_balls_found_with_correct_colors():
    found = detect(scenario())
    assert sorted(k for k, _ in found) == ['blue', 'jack', 'red', 'red']


def test_position_error_is_small_without_noise():
    errors = match_errors(scenario(), detect(scenario()))
    assert max(errors) < 0.005   # 5 mm 以内


@pytest.mark.parametrize('seed', [0, 1, 2])
def test_position_error_with_realsense_like_noise(seed):
    # 深度 2 mm・色 3 のノイズ (synthetic_camera_node の既定値)
    truth = scenario()
    errors = match_errors(truth, detect(truth, depth_noise=0.002, color_noise=3.0, seed=seed))
    assert max(errors) < 0.01    # 1 cm 以内


def test_nothing_found_on_empty_court():
    assert detect([]) == []


@pytest.mark.parametrize('gap', [0.0, 0.002])
def test_touching_balls_of_same_color_are_split(gap):
    truth = [RenderBall('red', np.array([0.30, 0.00, 0.03]), RADIUS),
             RenderBall('red', np.array([0.36 + gap, 0.00, 0.03]), RADIUS),
             RenderBall('red', np.array([0.30, 0.06 + gap, 0.03]), RADIUS)]   # 3 個が L 字にくっつく
    found = detect(truth, depth_noise=0.002, color_noise=3.0)
    assert sorted(k for k, _ in found) == ['red', 'red', 'red']
    assert max(match_errors(truth, found)) < 0.01


def test_ball_on_plane_finds_center_from_tilted_camera():
    # カメラは (0.2, 0.1, 0.4) で、真下を向いて少し傾いている. ボールの中心を画像に写し、平面との交点で戻す
    pitch = 0.1
    down = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1]], float)
    tilt = np.array([[np.cos(pitch), 0, np.sin(pitch)], [0, 1, 0], [-np.sin(pitch), 0, np.cos(pitch)]])
    rotation, camera = tilt @ down, np.array([0.2, 0.1, 0.4])
    ball = np.array([0.27, 0.03, 0.0375])
    p = rotation.T @ (ball - camera)
    fx, fy, cx, cy = 610.0, 610.0, 320.0, 240.0
    u, v = fx * p[0] / p[2] + cx, fy * p[1] / p[2] + cy
    found = ball_on_plane(u, v, 0.0375, fx, fy, cx, cy, rotation, camera)
    assert np.linalg.norm(found - ball) < 1e-9
    assert expected_radius_px(ball, 0.0375, fx, camera) == pytest.approx(
        fx * 0.0375 / np.linalg.norm(ball - camera))


def test_ball_on_plane_looking_up_is_none():
    assert ball_on_plane(320, 240, 0.0, 610, 610, 320, 240, np.eye(3), np.zeros(3)) is None


def test_bump_height_separates_ball_from_flat_floor():
    """平らな床はほぼ 0、球は盛り上がって見える (カメラは真下を向いている)."""
    fx = fy = 600.0
    cx, cy = 320.0, 240.0
    height, width = 480, 640
    # カメラは床から 1.0 m の高さで真下を向く. base_link の z = -1.0 + 距離
    rotation = np.array([[1.0, 0, 0], [0, -1.0, 0], [0, 0, -1.0]])   # 光軸 (カメラの z) が base の -z
    position = np.array([0.0, 0.0, 0.0])
    floor = np.full((height, width), 1000, np.uint16)   # 1.0 m
    flat = bump_height(floor, 320, 240, 25, fx, fy, cx, cy, rotation, position)
    assert abs(flat) < 0.005
    ball = floor.copy()
    yy, xx = np.mgrid[0:height, 0:width]
    ball[(xx - 320) ** 2 + (yy - 240) ** 2 <= 20 ** 2] = 940   # 6 cm 近い (盛り上がり)
    assert bump_height(ball, 320, 240, 25, fx, fy, cx, cy, rotation, position) == pytest.approx(0.06, abs=0.005)
    # 深度が取れない (すべて 0) ときは None
    assert bump_height(np.zeros((height, width), np.uint16), 320, 240, 25, fx, fy, cx, cy,
                                 rotation, position) is None


def test_estimate_diameter_uses_center_distance():
    assert detection.estimate_diameter(18, 0.97, RADIUS, 600) == pytest.approx(0.06)


def position(method, depth, radius_px=18):
    # 真下を向いたカメラから、台の上のボールの中心までちょうど 1 m とする.
    blob = detection.Blob('red', 320, 240, radius_px, 1.0)
    return detection.ball_position(
        blob, method, depth, RADIUS, 0.0, 600, 600, 320, 240,
        np.diag([1, -1, -1]), np.array([0.2, 0.1, 1.03]),
        min_depth=0.2, max_depth=2.0, max_height_error=0.03, max_size_error=0.35)


@pytest.mark.parametrize('method', ['depth', 'hybrid'])
def test_valid_depth_takes_priority(method):
    p, diameter = position(method, 0.96)
    assert p == pytest.approx([0.2, 0.1, 0.04])
    assert diameter == pytest.approx(0.0594)


@pytest.mark.parametrize('method, depth', [('plane', 0.96), ('hybrid', None),
                                           ('hybrid', 0.5), ('hybrid', 2.1)])
def test_plane_and_hybrid_check_size(method, depth):
    p, diameter = position(method, depth)
    assert p == pytest.approx([0.2, 0.1, RADIUS])
    assert diameter == pytest.approx(2 * RADIUS)
    assert position(method, depth, radius_px=40) is None


@pytest.mark.parametrize('depth', [None, 0.5, 2.1])
def test_depth_does_not_fall_back_to_plane(depth):
    assert position('depth', depth) is None


def test_circularity_rejects_long_rectangle():
    image = np.zeros((100, 160, 3), np.uint8)
    image[40:60, 20:140] = (0, 0, 255)
    assert find_blobs(image, HSV_RANGES, 5, 80, min_score=0.0)
    assert not find_blobs(image, HSV_RANGES, 5, 80, min_score=0.0, min_circularity=0.65)
