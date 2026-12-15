"""throw_math.py のテスト（ROS を起動せずに動く）."""

import math

import numpy as np
import pytest

from boccia_manipulation.throw_math import (
    ELBOW_JOINT,
    TILT_JOINT,
    ThrowStyle,
    plan_swing,
    predict_landing,
    throw_joint_angles,
)


def test_release_happens_during_constant_speed():
    """リリースが一定速度区間で行われること."""

    plan = plan_swing(
        release_position=0.3,
        speed=0.5,
        margin_before=0.1,
        margin_after=0.15,
    )

    assert len(plan.points) == 4

    start, acceleration_end, release, end = plan.points

    # 加速開始時は静止
    assert start[4] == pytest.approx(0.0)
    assert start[5] == pytest.approx(0.0)
    assert start[6] == pytest.approx(0.0)

    # 加速終了からリリースまで一定速度
    assert acceleration_end[4] == pytest.approx(release[4])
    assert acceleration_end[5] == pytest.approx(release[5])
    assert acceleration_end[6] == pytest.approx(release[6])

    # リリース時刻
    assert plan.release_time == pytest.approx(release[0])

    # リリース後は減速して停止
    assert end[4] == pytest.approx(0.0)
    assert end[5] == pytest.approx(0.0)
    assert end[6] == pytest.approx(0.0)

    # 軌道の時間関係
    assert plan.start == pytest.approx(0.0)
    assert plan.end == pytest.approx(end[0])
    assert start[0] < acceleration_end[0] < release[0] < end[0]

    # 後ろ（プラス側）から前（マイナス側）へ振る
    assert start[1] > release[1]


def test_invalid_speed():
    """速度が0以下の場合はエラー."""

    with pytest.raises(ValueError):
        plan_swing(
            release_position=0.3,
            speed=0.0,
        )

    with pytest.raises(ValueError):
        plan_swing(
            release_position=0.3,
            speed=-0.5,
        )


def test_invalid_release_position():
    """リリース位置が不正な場合はエラー."""

    with pytest.raises(ValueError):
        plan_swing(
            release_position=0.0,
            speed=0.5,
        )

    with pytest.raises(ValueError):
        plan_swing(
            release_position=0.6,
            speed=0.5,
        )


def test_predict_landing_horizontal_throw():
    """水平投射の着地点を計算できること."""

    h, v, r = 0.5, 1.0, 0.03

    x, y = predict_landing(
        position=(0.0, 0.0, h + r),
        velocity=(v, 0.0, 0.0),
        radius=r,
    )

    # 着地までの時間
    t = math.sqrt(2.0 * h / 9.81)

    # 空中を飛ぶ距離
    landing_x = v * t

    # 摩擦による停止距離
    stop_time = v / (0.38 * 9.81)
    expected_x = landing_x + 0.5 * v * stop_time

    assert x == pytest.approx(expected_x)
    assert y == pytest.approx(0.0)


def test_predict_landing_upward_throw():
    """上向きに投げた場合の着地点を計算できること."""

    z0, vz, r = 0.5, 0.2, 0.03
    vx, vy = 0.5, 0.5

    t = (
        vz + math.sqrt(vz**2 + 2.0 * 9.81 * (z0 - r))
    ) / 9.81

    x, y = predict_landing(
        position=(0.0, 0.0, z0),
        velocity=(vx, vy, vz),
        radius=r,
    )

    horizontal_speed = math.hypot(vx, vy)
    stop_time = horizontal_speed / (0.38 * 9.81)

    expected_x = vx * (t + 0.5 * stop_time)
    expected_y = vy * (t + 0.5 * stop_time)

    assert x == pytest.approx(expected_x)
    assert y == pytest.approx(expected_y)


def test_predict_landing_zero_horizontal_velocity():
    """水平速度が0の場合は空中落下位置を返すこと."""

    x, y = predict_landing(
        position=(1.0, 2.0, 0.53),
        velocity=(0.0, 0.0, 0.0),
        radius=0.03,
    )

    assert x == pytest.approx(1.0)
    assert y == pytest.approx(2.0)


def test_overhand_style_keeps_elbow_straight():
    """上手投げでは肘を伸ばした状態を維持すること."""

    style = ThrowStyle(
        bend=-1.55,
        wrist=1.5708,
        elbow=0.0,
        release_position=0.3,
    )

    q = throw_joint_angles(
        style,
        direction=0.0,
        elbow=0.3,
        tilt=0.3,
    )

    assert q[TILT_JOINT] == pytest.approx(0.3)
    assert q[ELBOW_JOINT] == pytest.approx(0.0)


def test_underhand_style_extends_elbow_as_shoulder_swings_forward():
    """下手投げでは前方に振ると肘が伸びること."""

    style = ThrowStyle(
        bend=1.5,
        wrist=1.5708,
        elbow=-2.2,
        release_position=0.3,
        elbow_ref=-2.2,
        swing_elbow_ref=0.0,
        elbow_ratio=2.0,
    )

    behind = throw_joint_angles(
        style,
        direction=0.0,
        elbow=0.1,
        tilt=0.0,
    )[ELBOW_JOINT]

    front = throw_joint_angles(
        style,
        direction=0.0,
        elbow=-0.1,
        tilt=0.0,
    )[ELBOW_JOINT]

    assert behind == pytest.approx(-2.4)
    assert front == pytest.approx(-2.0)

    # 前に振ると肘角度が大きくなり、伸びる
    assert front > behind
