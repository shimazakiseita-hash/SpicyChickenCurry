"""振り子投げの軌道と、動く前の確認のテスト."""

import numpy as np
import pytest

from boccia_manipulation.move_ball_server import (
    MotionError, ball_hits_table, plan_pendulum, validate_pendulum,
)


def test_pendulum_accelerates_releases_and_stops():
    plan = plan_pendulum(4.0, -1.25, -1.12, 0.40, 40.0)

    assert plan.start_tilt == pytest.approx(-1.52)
    assert plan.release_time == pytest.approx(0.1175)
    assert plan.end_tilt == pytest.approx(-1.05)
    for point, expected in zip(plan.points, [
        (0.0, -1.52, 0.0), (0.1, -1.32, 4.0),
        (0.1175, -1.25, 4.0), (0.2175, -1.05, 0.0),
    ], strict=True):
        assert point == pytest.approx(expected)
    for (t0, q0, v0), (t1, q1, v1) in zip(plan.points, plan.points[1:]):
        assert t1 > t0
        assert q1 - q0 == pytest.approx((v0 + v1) * (t1 - t0) / 2)


def test_pendulum_can_release_as_acceleration_ends():
    plan = plan_pendulum(2.0, -1.25, -1.0, 0.5, 8.0)
    assert plan.points == [(0.0, -1.5, 0.0), (0.25, -1.25, 2.0), (0.5, -1.0, 0.0)]
    assert plan.release_time == 0.25


@pytest.mark.parametrize('speed, release, takeback, accel', [
    (0.0, -1.25, 0.4, 40.0), (4.0, float('nan'), 0.4, 40.0),
    (4.0, -1.25, 0.0, 40.0), (4.0, -1.25, 0.4, -1.0),
    (4.0, -1.45, 0.4, 40.0), (4.0, -1.0, 0.4, 40.0),
])
def test_pendulum_rejects_invalid_motion(speed, release, takeback, accel):
    with pytest.raises(MotionError):
        plan_pendulum(speed, release, -1.12, takeback, accel)


def check_pendulum(shoulder_min=-1.606, shoulder_max=1.606, shoulder_speed=4.8,
                   elbow=-2.0, collides=lambda q: False):
    plan = plan_pendulum(4.0, -1.25, -1.12, 0.40, 40.0)
    validate_pendulum(plan, -1.12, lambda tilt: np.array([tilt, elbow]),
                      np.array([shoulder_min, -2.81]), np.array([shoulder_max, 0.0]),
                      [shoulder_speed, 4.8], 0, collides)


def test_pendulum_within_limits():
    check_pendulum()


@pytest.mark.parametrize('limits', [
    {'shoulder_min': -1.5}, {'shoulder_max': -1.1}, {'elbow': -3.0},
])
def test_pendulum_rejects_joint_angles_outside_limits(limits):
    with pytest.raises(MotionError, match='可動範囲'):
        check_pendulum(**limits)


def test_pendulum_rejects_joint_speed_above_limit():
    with pytest.raises(MotionError, match='肩の速さ'):
        check_pendulum(shoulder_speed=3.5)


def test_pendulum_checks_between_trajectory_points():
    def collides(q):
        # 机の前にある球でも、途中で角に近づくと当たる
        x = 0.12 + abs(q[0] + 1.4)
        return ball_hits_table((x, 0.0, -0.01), 0.0375, 0.0, 0.10)

    assert not collides([-1.52])
    assert not collides([-1.32])
    with pytest.raises(MotionError, match='机'):
        check_pendulum(collides=collides)


@pytest.mark.parametrize('center, collides', [
    ((0.12, 0, 0.02), True), ((0.13, 0, 0.03), False),
    ((0.12, 0, -0.10), True), ((0.15, 0, -0.10), False),
])
def test_ball_clearance_at_table_corner(center, collides):
    assert ball_hits_table(center, 0.0375, 0.0, 0.10) == collides
