"""転がすときの送り出しの軌道を確かめる."""

import pytest

from boccia_manipulation.move_ball_server import MotionError, plan_roll


def test_roll_accelerates_cruises_and_stops():
    speed, accel, cruise = 0.32, 3.0, 0.03
    points, release_time, release_distance = plan_roll(speed, accel, cruise)
    t_acc = speed / accel
    d_acc = speed * t_acc / 2

    assert points[0] == (0.0, 0.0, 0.0)
    assert release_time == pytest.approx(t_acc + cruise / speed)
    assert release_distance == pytest.approx(d_acc + cruise)
    assert next(point for point in points if point[0] == release_time) == pytest.approx(
        (release_time, release_distance, speed))
    assert points[-1] == pytest.approx((release_time + t_acc, 2 * d_acc + cruise, 0.0))

    for (t0, x0, v0), (t1, x1, v1) in zip(points, points[1:]):
        dt = t1 - t0
        assert 0 < dt <= 0.01 + 1e-12
        assert x1 - x0 == pytest.approx((v0 + v1) * dt / 2)
        expected = accel if t1 <= t_acc else 0.0 if t1 <= release_time else -accel
        assert (v1 - v0) / dt == pytest.approx(expected)


def test_roll_can_release_at_end_of_acceleration():
    points, release_time, release_distance = plan_roll(0.3, 3.0, 0.0)
    release = [point for point in points if point[0] == release_time]
    assert len(release) == 1
    assert release[0] == pytest.approx((0.1, 0.015, 0.3))


@pytest.mark.parametrize('speed, accel, cruise', [
    (0.0, 3.0, 0.03), (float('inf'), 3.0, 0.03), (0.3, -3.0, 0.03), (0.3, 3.0, -0.03),
])
def test_roll_rejects_invalid_parameters(speed, accel, cruise):
    with pytest.raises(MotionError):
        plan_roll(speed, accel, cruise)
