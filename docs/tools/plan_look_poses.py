"""URDF とコートの設定から、手首のカメラで見る姿勢を探す."""

from itertools import product
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

import numpy as np
import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKSPACE = ROOT / 'ros2_ws'
DESCRIPTION = WORKSPACE / 'src/crane_x7_description'
COURT = WORKSPACE / 'src/boccia/boccia_bringup/config/court.yaml'
GRIPPER = 'crane_x7_gripper_base_link'
CAMERA = 'camera_link'
FINGERS = ('crane_x7_gripper_finger_a_link', 'crane_x7_gripper_finger_b_link')
LIMITS = np.tan(np.deg2rad([65, 40]) / 2)   # カラーの視野 [横, 縦] 度. D415 の値. 手首の D435 (69 × 42) は少し広いので、この計算は控えめ


def rotation(axis, angle):
    """1 個または複数の角度から、軸まわりの回転を作る."""
    x, y, z = axis
    cross = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    cosine = np.cos(angle)[..., None, None]
    sine = np.sin(angle)[..., None, None]
    return cosine * np.eye(3) + sine * cross + (1 - cosine) * np.outer(axis, axis)


def origin(element):
    pose = element.find('origin')
    xyz = np.fromstring(pose.get('xyz', '0 0 0') if pose is not None else '0 0 0', sep=' ')
    rpy = np.fromstring(pose.get('rpy', '0 0 0') if pose is not None else '0 0 0', sep=' ')
    rx, ry, rz = [rotation(axis, angle) for axis, angle in zip(np.eye(3), rpy)]
    transform = np.eye(4)
    transform[:3, :3] = rz @ ry @ rx
    transform[:3, 3] = xyz
    return transform


def expand_urdf():
    # ワークスペースを source していないときも、xacro がパッケージを見つけられるようにする.
    description_prefix = WORKSPACE / 'install/crane_x7_description'
    prefixes = [str(description_prefix), str(WORKSPACE / 'install')]
    if os.environ.get('AMENT_PREFIX_PATH'):
        prefixes.append(os.environ['AMENT_PREFIX_PATH'])
    env = dict(os.environ, AMENT_PREFIX_PATH=os.pathsep.join(prefixes))
    xacro = DESCRIPTION / 'urdf/crane_x7.urdf.xacro'
    return ET.fromstring(subprocess.check_output(['xacro', str(xacro), 'use_d435:=true'], env=env))


def chain_to_camera(robot):
    by_child = {joint.find('child').get('link'): joint for joint in robot.findall('joint')}
    chain = []
    link = CAMERA
    while link != 'base_link':
        joint = by_child[link]
        chain.append(joint)
        link = joint.find('parent').get('link')
    return chain[::-1]


def forward_kinematics(chain, angles):
    transforms = {}
    transform = np.broadcast_to(np.eye(4), (len(angles), 4, 4))
    index = 0
    for joint in chain:
        transform = transform @ origin(joint)
        if joint.get('type') == 'revolute':
            axis = np.fromstring(joint.find('axis').get('xyz'), sep=' ')
            transform[:, :3, :3] = transform[:, :3, :3] @ rotation(
                axis / np.linalg.norm(axis), angles[:, index])
            index += 1
        transforms[joint.find('child').get('link')] = transform
    return transforms


def box_corners(lower, upper):
    return np.array(list(product(*zip(lower, upper))))


def collision_bounds(robot, link):
    collision = robot.find(f"link[@name='{link}']/collision")
    geometry = collision.find('geometry')
    box = geometry.find('box')
    if box is not None:
        half_size = np.fromstring(box.get('size'), sep=' ') / 2
        corners = box_corners(-half_size, half_size)
    else:
        mesh = geometry.find('mesh')
        path = DESCRIPTION / mesh.get('filename').removeprefix('package://crane_x7_description/')
        # バイナリ STL の三角形 (法線 3 個、頂点 9 個、属性 2 バイト).
        triangles = np.fromfile(path, dtype=np.dtype([('values', '<f4', (12,)), ('attr', '<u2')]),
                                offset=84)
        vertices = triangles['values'][:, 3:].reshape(-1, 3)
        vertices = vertices * np.fromstring(mesh.get('scale', '1 1 1'), sep=' ')
        corners = box_corners(vertices.min(axis=0), vertices.max(axis=0))
    pose = origin(collision)
    return corners @ pose[:3, :3].T + pose[:3, 3]


def clear_of_surfaces(robot, transforms, floor_z):
    safe = np.ones(len(transforms[CAMERA]), dtype=bool)
    for link in (GRIPPER, CAMERA, *FINGERS):
        corners = collision_bounds(robot, link)
        if link in FINGERS:
            # 指の開き方によらず、回転軸の根元からの最大距離で指全体を囲う.
            joint = robot.find(f"joint[@name='{link.removesuffix('_link')}_joint']")
            parent = transforms[GRIPPER]
            center = (parent @ origin(joint))[:, :3, 3]
            lower = center - np.linalg.norm(corners, axis=1).max()
        else:
            pose = transforms[link]
            lower = (corners @ pose[:, :3, :3].transpose(0, 2, 1)
                     + pose[:, None, :3, 3]).min(axis=1)
        safe &= (lower[:, 2] > floor_z) & ((lower[:, 0] > 0.10) | (lower[:, 2] > 0))   # 机の前の端は x = 0.10 (move_ball.yaml の table_front_x)
    return safe


def rectangle(x, y, z, length, width, yaw=0, samples=32):
    # 同じ面積の小さな区画に分け、中心が写るかを数える.
    fraction = (np.arange(samples) + 0.5) / samples
    u, v = np.meshgrid(length * fraction, width * fraction)
    points = np.column_stack((u.ravel(), v.ravel(), np.zeros(u.size)))
    return points @ rotation([0, 0, 1], yaw).T + [x, y, z]


def visibility(cameras, points):
    offset = points - cameras[:, None, :3, 3]
    local = offset @ cameras[:, :3, :3]
    # camera_link は x が前、y が左、z が上.
    forward, left, up = local.transpose(2, 0, 1)
    distance_sq = np.sum(local ** 2, axis=-1)
    visible = ((forward > 0)
               & (np.abs(left) <= forward * LIMITS[0])
               & (np.abs(up) <= forward * LIMITS[1])
               & (distance_sq >= 0.3 ** 2) & (distance_sq <= 2.0 ** 2))
    return visible, distance_sq, forward


def best_pose(cameras, points):
    best_score = (0, 0.0)
    best_index = None
    for start in range(0, len(cameras), 256):
        batch = cameras[start:start + 256]
        visible, _, forward = visibility(batch, points)
        coverage = visible.sum(axis=1)
        # 同じ面積が見えるなら、画像の中で対象が大きく写る姿勢を選ぶ.
        # 平面の小区画が画像に写る面積は、高さ / 前方距離³ に比例する.
        projected = (np.sum(np.where(visible, 1 / np.maximum(forward, 0.01) ** 3, 0),
                            axis=1) * np.abs(batch[:, 2, 3] - points[0, 2]))
        index = np.lexsort((projected, coverage))[-1]
        score = (coverage[index], projected[index])
        if coverage[index] > 0 and score > best_score:
            best_score = score
            best_index = start + index
    return best_index


def main():
    config = yaml.safe_load(COURT.read_text())
    area = config['supply_area']
    court = config['court']
    floor_z = court['surface_z']
    supply_args = (area['x_min'], area['y_min'], 0,
                   area['x_max'] - area['x_min'], area['y_max'] - area['y_min'])
    x, y = court['origin']['x'], court['origin']['y']
    length, width, yaw = court['length'], court['width'], court['yaw']
    court_args = (x, y, floor_z, length, width, yaw)
    half = length / 2
    near_args = (x, y, floor_z, half, width, yaw)
    far_args = (x + half * np.cos(yaw), y + half * np.sin(yaw), floor_z, half, width, yaw)

    robot = expand_urdf()
    chain = chain_to_camera(robot)
    limits = [joint.find('limit') for joint in chain if joint.get('type') == 'revolute']
    lower = np.array([float(limit.get('lower')) for limit in limits]) + 0.01
    upper = np.array([float(limit.get('upper')) for limit in limits]) - 0.01
    upper[1] = min(upper[1], 0.5)

    rng = np.random.default_rng(20)
    # 広く探したあと、以前の見る姿勢に近い形も多めに調べる.
    wide = rng.uniform(lower, upper, size=(40_000, len(limits)))
    nearby = rng.normal([0, 0.3, 0, -1.5, 0, -1.3, -1.5708],
                        [0.9, 0.35, 0.45, 0.65, 0.5, 0.5, 0.6],
                        size=(30_000, len(limits)))
    nearby = nearby[np.all((nearby >= lower) & (nearby <= upper), axis=1)]
    # 出力する角度で安全条件と写る範囲を調べる.
    angles = np.concatenate((wide, nearby)).round(4)
    transforms = forward_kinematics(chain, angles)
    safe = clear_of_surfaces(robot, transforms, floor_z)
    angles, cameras = angles[safe], transforms[CAMERA][safe]

    print('| 対象 | 姿勢 (rad) | 写る面積 | 距離 (m) |')
    print('| --- | --- | ---: | ---: |')
    rows = []
    court_masks = []
    used = []
    for name, area_args, report_args in (('置き場', supply_args, supply_args),
                                         ('コート (手前)', near_args, court_args),
                                         ('コート (奥)', far_args, court_args)):
        available = np.flatnonzero(~np.isin(np.arange(len(cameras)), used))
        choice = best_pose(cameras[available], rectangle(*area_args))
        if choice is None:
            raise SystemExit(f'{name}を見る姿勢が見つかりませんでした')
        index = available[choice]
        used.append(index)
        visible, distance_sq, _ = visibility(cameras[[index]], rectangle(*report_args, samples=128))
        mask = visible[0]
        if report_args == court_args:
            court_masks.append(mask)
        row = ', '.join(f'{angle:.4f}' for angle in angles[index])
        distance = np.sqrt(distance_sq[0, mask])
        rows.append(row)
        print(f'| {name} | {row} | {mask.mean():.1%} | '
              f'{distance.min():.2f}〜{distance.max():.2f} |')
    print(f'| コートの合計 | | {np.any(court_masks, axis=0).mean():.1%} | |')

    print('\n    look_joints: [' + ',\n                  '.join(rows) + ']')


if __name__ == '__main__':
    main()
