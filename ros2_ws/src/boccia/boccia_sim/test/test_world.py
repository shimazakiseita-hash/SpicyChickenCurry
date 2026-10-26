"""world.py のテスト: 設定ファイルから作ったワールドの中身が、設定と合っているか."""

import math
import xml.etree.ElementTree as ET

from boccia_sim.world import make_world

COURT = {'court': {'origin': {'x': 0.15, 'y': -0.25}, 'length': 0.40, 'width': 0.50, 'surface_z': 0.0}}
EXTRINSICS = {'translation': {'x': 0.35, 'y': 0.01, 'z': 0.80},
              'rotation_rpy': {'roll': 0.0, 'pitch': 1.5708, 'yaw': 0.1}}


def pose(model):
    return [float(v) for v in model.find('pose').text.split()]


def test_court_and_camera_follow_config():
    world = ET.fromstring(make_world(COURT, EXTRINSICS, base_z=1.015)).find('world')
    assert world.get('name') == 'default'          # crane_x7_with_table.launch.py と ball_spawner が使う名前
    models = {m.get('name'): m for m in world.findall('model')}
    x, y, z, *_ = pose(models['boccia_court'])
    assert (x, y) == (0.35, 0.0) and abs(z - 1.015) < 0.001                  # コートの中心
    assert pose(models['boccia_camera']) == [0.35, 0.01, 1.815, 0.0, 1.5708, 0.1]   # base_link + 取り付け位置
    sensor = models['boccia_camera'].find('link/sensor')
    assert sensor.find('gz_frame_id').text == 'camera_color_optical_frame'
    hfov = float(sensor.find('camera/horizontal_fov').text)
    assert abs(320 / math.tan(hfov / 2) - 615.0) < 1e-6                      # fx = 615 画素になる画角
    plugins = [p.get('name') for p in world.findall('plugin')]
    assert 'gz::sim::systems::Sensors' in plugins                            # これが無いとカメラが動かない


def test_without_camera():
    world = ET.fromstring(make_world(COURT, EXTRINSICS, camera=False)).find('world')
    assert [m.get('name') for m in world.findall('model')] == ['boccia_court']
