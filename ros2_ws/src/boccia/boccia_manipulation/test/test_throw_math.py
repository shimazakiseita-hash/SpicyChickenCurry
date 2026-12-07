"""throw_math.py のテスト (ROS を起動せずに動く)."""

import math

import numpy as np
import pytest
from boccia_manipulation.throw_math import plan_swing, predict_landing


def tilt_at(plan, t):
    """振りの軌道 (各区間を 3 次式でつなぐ. コントローラと同じ考え方) の t での角度."""
    pts = plan.points
    for (t0, p0, v0), (t1, p1, v1) in zip(pts, pts[1:]):
        if t0 <= t <= t1:
            h = t1 - t0
            s = (t - t0) / h
            h00, h10 = 2 * s**3 - 3 * s**2 + 1, s**3 - 2 * s**2 + s
            h01, h11 = -2 * s**3 + 3 * s**2, s**3 - s**2
            return h00 * p0 + h10 * h * v0 + h01 * p1 + h11 * h * v1
    raise ValueError(t)


def test_release_happens_during_cruise_at_release_tilt():
    plan = plan_swing(speed=1.5, release_tilt=0.1, accel=6.0)
    (_, start, v0), (t1, _, v1), (t2, _, v2), (_, end, v3) = plan.points
    assert v0 == 0 and v3 == 0 and v1 == v2 == -1.5
    assert t1 < plan.release_time < t2                 # 一定の速さの区間で離す
    assert tilt_at(plan, plan.release_time) == pytest.approx(0.1, abs=1e-9)
    assert start > 0.1 > end                           # 後ろから前へ


def test_invalid_speed():
    with pytest.raises(ValueError):
        plan_swing(speed=0.0, release_tilt=0.0, accel=5.0)


def test_predict_landing_horizontal_throw():
    # 高さ h から水平に v で投げると、t = sqrt(2h/g) 後に x = v t の位置に落ちる
    surface_z, z, v, r = -0.75, 0.5, 1.0, 0.0375
    h = z - (surface_z + r)
    x, y = predict_landing((0.10, 0.0, z), (v, 0.0, 0.0), radius=r, surface_z=surface_z)
    assert x == pytest.approx(0.10 + v * math.sqrt(2 * h / 9.81))
    assert y == pytest.approx(0.0)


def test_predict_landing_upward_throw():
    # 上向きの速度があると、z(t) = z0 + vz t - g t^2 / 2 が半径の高さになる時刻で落ちる
    z0, vz, r = 0.5, 0.2, 0.03
    t = (vz + math.sqrt(vz**2 + 2 * 9.81 * (z0 - r))) / 9.81
    x, y = predict_landing((0.0, 0.0, z0), (0.5, 0.5, vz), radius=r)
    assert x == pytest.approx(0.5 * t) and y == pytest.approx(0.5 * t)
    assert np.hypot(x, y) == pytest.approx(0.5 * math.sqrt(2) * t)


def test_overhand_style_keeps_elbow_straight():
    from boccia_manipulation.throw_math import ELBOW_JOINT, TILT_JOINT, ThrowStyle, throw_joint_angles
    style = ThrowStyle(bend=-1.55, wrist=1.5708)
    q = throw_joint_angles(style, 0.0, 0.3)
    assert q[TILT_JOINT] == 0.3 and q[ELBOW_JOINT] == 0.0


def test_underhand_style_extends_elbow_as_shoulder_swings_forward():
    from boccia_manipulation.throw_math import ELBOW_JOINT, ThrowStyle, throw_joint_angles
    style = ThrowStyle(bend=1.5, wrist=1.5708, elbow_ref=-2.2, tilt_ref=0.0, elbow_ratio=2.0)
    behind = throw_joint_angles(style, 0.0, 0.1)[ELBOW_JOINT]
    front = throw_joint_angles(style, 0.0, -0.1)[ELBOW_JOINT]
    assert behind == pytest.approx(-2.4) and front == pytest.approx(-2.0)   # 前に振ると肘が伸びる
