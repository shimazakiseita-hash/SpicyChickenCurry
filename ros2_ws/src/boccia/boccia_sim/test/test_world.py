"""world.py のテスト: 設定ファイルから作ったワールドの中身が、設定と合っているか."""

import math
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

from boccia_sim.world import make_world

BRINGUP = Path(__file__).resolve().parents[2] / 'boccia_bringup'
COURT = yaml.safe_load((BRINGUP / 'config' / 'court.yaml').read_text())
EXTRINSICS = {'translation': {'x': 0.35, 'y': 0.01, 'z': 0.80},
              'rotation_rpy': {'roll': 0.0, 'pitch': 1.5708, 'yaw': 0.1}}


def pose(model):
    return [float(v) for v in model.find('pose').text.split()]


def test_court_and_camera_follow_config():
    world = ET.fromstring(make_world(COURT, EXTRINSICS, base_z=1.015)).find('world')
    assert world.get('name') == 'default'          # crane_x7_with_table.launch.py と ball_spawner が使う名前
    models = {m.get('name'): m for m in world.findall('model')}
    x, y, z, *_ = pose(models['boccia_court'])
    c = COURT['court']   # コートの中心 (court.yaml から)
    assert (x, y) == pytest.approx((c['origin']['x'] + c['length'] / 2, c['origin']['y'] + c['width'] / 2))
    assert z == pytest.approx(1.015 + COURT['court']['surface_z'] + 0.0002)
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


def test_table_and_floor_fit_court_config():
    world = ET.parse(BRINGUP / 'launch' / 'table_and_floor.sdf').getroot().find('world')
    assert world.get('name') == 'default'
    table = world.find("model[@name='boccia_table']")
    floor = world.find("model[@name='boccia_floor']")
    tx, ty, tz, *_ = pose(table)
    fx, fy, fz, *_ = pose(floor)
    tl, tw, th = map(float, table.findtext('link/collision/geometry/box/size').split())
    fl, fw, fh = map(float, floor.findtext('link/collision/geometry/box/size').split())

    assert (tx - tl / 2, tx + tl / 2) == pytest.approx((-0.60, 0.25))   # 机の前の端 x = 0.25 (2026-12-19)
    assert (ty - tw / 2, ty + tw / 2) == pytest.approx((-0.60, 0.60))
    assert tz + th / 2 == pytest.approx(1.015)
    assert tz - th / 2 == pytest.approx(fz + fh / 2)
    assert fz + fh / 2 - 1.015 == pytest.approx(COURT['court']['surface_z'])
    assert fx + fl / 2 == pytest.approx(3.00)
    assert (fy - fw / 2, fy + fw / 2) == pytest.approx((-1.50, 1.50))
