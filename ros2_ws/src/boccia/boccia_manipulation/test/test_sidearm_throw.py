"""サイドスローの振りと、床の目標からの逆算を確かめる."""

import csv
import math
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
from boccia_interfaces.action import ThrowBall

from boccia_manipulation.move_ball_server import (
    MotionError, MoveBallServer, plan_sidearm, sidearm_release, sidearm_release_pan,
)
from boccia_manipulation.targeting import (
    SIDEARM_RADIUS, TableEntry, aim, aim_sidearm, load_table, reach_range,
)
from boccia_manipulation.throw_math import GRAVITY, PAN_JOINT, TILT_JOINT


def plan(speed=4.0, direction=0.0, windup=1.4, accel=40.0, stop=0.6):
    return plan_sidearm(speed, direction, windup, accel, stop, -2.74, 2.74, 4.8)


def test_sidearm_accelerates_releases_and_stops():
    swing = plan(stop=0.1)
    start, accelerated, released, stopped = swing.points
    assert start == (0.0, -2.74, 0.0)
    assert accelerated == pytest.approx((0.1, -2.54, 4.0))
    assert released == pytest.approx((swing.release_time, -math.pi / 2, 4.0))
    assert stopped == pytest.approx((swing.release_time + 0.05, -math.pi / 2 + 0.1, 0.0))


@pytest.mark.parametrize('options', [
    {'speed': 4.9},
    {'direction': math.nan},
    {'windup': 0.05},
    {'direction': math.pi / 2 - 2.73},
    {'direction': math.pi / 2 + 2.70},
])
def test_sidearm_rejects_motion_outside_limits(options):
    with pytest.raises(MotionError):
        plan(**options)


def test_sidearm_controller_trajectory_moves_only_pan():
    def joints(pan, tilt):
        return [PAN_JOINT, TILT_JOINT, 'elbow'], np.array([pan, tilt, -0.15])

    server = SimpleNamespace(arm_joints=joints, send_throw_trajectory=lambda trajectory: trajectory)
    swing = plan()
    trajectory = MoveBallServer.send_swing(server, 0.0, swing, sidearm_tilt=-1.3)
    for point, (t, pan, speed) in zip(trajectory.points, swing.points, strict=True):
        assert point.positions == pytest.approx([pan, -1.3, -0.15])
        assert point.velocities == pytest.approx([speed, 0.0, 0.0])
        assert point.time_from_start.sec + point.time_from_start.nanosec * 1e-9 == pytest.approx(t)


@pytest.mark.parametrize('direction', [0.0, 0.6, 2.0, 2 * math.pi])
def test_sidearm_release_pan_and_tangent(direction):
    radius, height, speed = 0.59, 0.20, 3.0
    pan = sidearm_release_pan(direction)
    position, velocity = sidearm_release(radius, height, direction, speed)
    assert position == pytest.approx([radius * math.cos(pan), radius * math.sin(pan), height])
    assert velocity == pytest.approx([-position[1] * speed, position[0] * speed, 0.0])


@pytest.mark.parametrize('target', [(0.75, 0.0), (1.1, -0.08), (1.05, 0.20)])
def test_sidearm_aim_inverts_floor_landing(target):
    radius, height, ball_radius, floor = 0.59, 0.20, 0.0375, -0.75
    flight_time = math.sqrt(2 * (height - floor - ball_radius) / GRAVITY)
    direction, speed = aim_sidearm(*target, radius, flight_time)
    swing = plan(speed, direction)
    released_pan = swing.points[-2][1]
    assert released_pan == pytest.approx(sidearm_release_pan(direction))
    server = SimpleNamespace(court={'court': {'surface_z': floor}})
    landing = MoveBallServer.predict_throw(server, direction, released_pan, speed,
                                           diameter=2 * ball_radius, sidearm=(radius, height))
    assert landing == pytest.approx(target)


def test_sidearm_aim_requires_room_to_throw_along_tangent():
    assert aim_sidearm(0.3, 0.0, 0.59, 0.43) is None


def test_sidearm_table_predicts_gazebo_stops():
    root = Path(__file__).resolve().parents[5]
    table = root / 'ros2_ws/src/boccia/boccia_manipulation/config/throw_table.yaml'
    entries = load_table(table)
    csv_path = root / 'docs/data/sim_desk_sidearm_20261207.csv'
    stops = defaultdict(list)
    with csv_path.open(newline='') as stream:
        for row in csv.DictReader(stream):
            if row['success'] == 'True':
                stops[float(row['speed']), float(row['direction'])].append(
                    (float(row['final_x']), float(row['final_y'])))

    assert stops
    for (speed, direction), points in stops.items():
        entry = next(e for e in entries if e.style == 'sidearm' and e.speed == speed)
        release, _ = sidearm_release(SIDEARM_RADIUS, 0.20, direction, speed)
        predicted = release[:2] + entry.forward * np.array([math.cos(direction), math.sin(direction)])
        # 表は同じ速さと向きで投げたときの平均位置を記録している.
        assert math.dist(predicted, np.mean(points, axis=0)) <= 0.20
        chosen = aim(entries, *predicted, styles=('sidearm',))
        assert chosen is not None
        assert chosen.speed == pytest.approx(speed)
        assert chosen.direction == pytest.approx(direction)


def test_sidearm_table_interpolates_without_using_side_offset():
    entries = [TableEntry('sidearm', 0.0, 1.0, 0.5, -1.5, 0.10, 2),
               TableEntry('sidearm', 0.0, 3.0, 1.5, 0.2, 0.20, 2)]
    radius = 0.60
    chosen = aim(entries, 1.0, -radius, styles=('sidearm',), sidearm_radius=radius)
    assert chosen is not None
    assert chosen.speed == pytest.approx(2.0)
    assert chosen.direction == pytest.approx(0.0)
    assert reach_range(entries, ('sidearm',), sidearm_radius=radius) == pytest.approx(
        (math.hypot(0.5, radius), math.hypot(1.5, radius)))
    assert aim(entries, 1.6, -radius, styles=('sidearm',), sidearm_radius=radius) is None


def test_choose_aim_uses_calibrated_sidearm_speed(monkeypatch):
    entries = [TableEntry('sidearm', 0.0, 1.0, 0.5, -0.70, 0.10, 2),
               TableEntry('sidearm', 0.0, 3.0, 1.5, -0.70, 0.20, 2)]
    monkeypatch.setattr('boccia_manipulation.targeting.load_table', lambda path: entries)
    goal = ThrowBall.Goal(style=ThrowBall.Goal.STYLE_SIDEARM, aim=True)
    goal.target.x, goal.target.y = 1.0, -0.60
    result = ThrowBall.Result()
    server = SimpleNamespace(
        p={'throw_table': ''},
        sidearm_pose=lambda: (None, -1.3, 0.60, 0.20),
        arm_joints=lambda *args: ([PAN_JOINT], None),
        sidearm_plan=lambda speed, direction, names: plan(speed, direction),
    )
    assert MoveBallServer.choose_aim(server, goal, result) is None
    assert result.style == ThrowBall.Goal.STYLE_SIDEARM
    assert result.direction == pytest.approx(0.0)
    assert result.swing_speed == pytest.approx(2.0)
    assert result.release_tilt == pytest.approx(-math.pi / 2)
    assert result.expected_spread == pytest.approx(0.15)
