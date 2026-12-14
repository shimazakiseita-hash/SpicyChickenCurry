"""投球の計算（ROSやMoveItに依存しない部分）。

振りは、後ろ（プラス）から前（マイナス）へ動かす。

動作：
    静止
    → 一定角加速度で加速
    → 一定速度
    → 減速して停止

リリースは一定速度の区間で行う。
"""

from dataclasses import dataclass
import math

import numpy as np


FRICTION = 0.38
GRAVITY = 9.81

TILT_JOINT = 'crane_x7_shoulder_revolute_part_tilt_joint'
PAN_JOINT = 'crane_x7_shoulder_fixed_part_pan_joint'
ELBOW_JOINT = 'crane_x7_upper_arm_revolute_part_rotate_joint'
WRIST_BEND_JOINT = 'crane_x7_lower_arm_revolute_part_joint'
WRIST_JOINT = 'crane_x7_wrist_joint'
UPPER_ROTATE_FIXED = 'crane_x7_upper_arm_revolute_part_twist_joint'
WRIST_FIXED_JOINT = 'crane_x7_lower_arm_fixed_part_joint'

WRIST_FIXED_ANGLE = 1.57

link1 = 0.250  # [m]
link2 = 0.250  # [m]


@dataclass
class ThrowStyle:
    """投げ方の設定."""

    bend: float
    wrist: float
    elbow: float
    release_position: float

    elbow_ref: float = 0.0
    swing_elbow_ref: float = 0.0
    elbow_ratio: float = 0.0

    def get_elbow(self, swing_elbow: float) -> float:
        """振り角度から実際の肘角度を求める."""
        return self.elbow_ref + self.elbow_ratio * (
            self.swing_elbow_ref - swing_elbow
        )


def throw_joint_angles(
    style: ThrowStyle,
    direction: float,
    elbow: float,
    tilt: float
 ) -> dict[str, float]:
    """投げる姿勢の関節角を求める."""

    return {
        PAN_JOINT: direction,
        TILT_JOINT: tilt,
        ELBOW_JOINT: style.get_elbow(elbow),
        WRIST_BEND_JOINT: style.bend,
        WRIST_JOINT: style.wrist,
    }


@dataclass
class SwingPlan:
    """投球軌道."""

    points: list[tuple[float, float, float, float, float, float, float]]
    # (時刻, tilt, elbow, wrist, tilt速度, elbow速度, wrist速度)

    release_time: float
    # ボールを離す時刻 [s]

    start: float
    # 軌道開始時刻 [s]

    end: float
    # 軌道終了時刻 [s]


def plan_swing(
    bend: float,
    tilt: float,
    elbow: float,
    release_position: float,
    target_x: float,
    target_y: float,
    target_angle: float,
    accele: float,
    tilt_speed: float,
    tilt_accele: float,
    elbow_accele: float,
    bend_accele: float,
    speed: float,
    elbow_speed: float,
    bend_speed: float,
    angle_speed: float,
    margin_before: float = 0.1,
    margin_after: float = 0.15
) -> SwingPlan:

    """投球フォームから加速・リリース・減速までの軌道を作る.

    speed:
        リリース時の手先速度 [m/s]

    margin_before:
        最高速度に達してからリリースするまでの時間 [s]

    margin_after:
        リリース後に減速する時間 [s]
    """
    # ---------------------------------
    # 1. 逆運動学：リリース時の関節角度
    # ---------------------------------
    target_x = (release_position+speed**2/(2*GRAVITY*0.038))* math.cos(target_angle)
    target_y = (release_position+speed**2 /(2*GRAVITY*0.038))* math.sin(target_angle)
    cos_elbow = (
        release_position**2 - link1**2 - link2**2
    ) / (2.0 * link1 * link2)

    if not -1.0 <= cos_elbow <= 1.0:
        raise ValueError('release_positionがリンクの可動範囲外です')

    elbow = math.acos(cos_elbow)
    # 二等辺三角形の姿勢条件
    tilt = -1*(np.pi / 2.0 - elbow / 2.0)
    print(f"elbow= {elbow:.6f} rad ({np.degrees(elbow):.2f} deg)")
    elbow*=-1
    bend = tilt
    print("\n========== IK CALCULATION ==========")
    print(f"release_position = {release_position:.6f} m")
    print(f"cos_elbow        = {math.cos(elbow):.6f}")
    print(f"elbow            = {elbow:.6f} rad ({np.degrees(elbow):.2f} deg)")
    print(f"tilt             = {tilt:.6f} rad ({np.degrees(tilt):.2f} deg)")
    print(f"bend             = {bend:.6f} rad ({np.degrees(bend):.2f} deg)")
    print("====================================\n")
    # ---------------------------------
    # 2. 逆ヤコビアンによる関節角速度
    # ---------------------------------

    denominator = (
        link1 * np.cos(tilt)
        - link2 * np.cos(tilt + elbow)
    )

    if abs(denominator) < 1e-8:
        raise ValueError('速度計算で特異点に近づいています')

    tilt_speed = speed / denominator

    wrist_speed = tilt_speed
    elbow_speed = -2.0 * tilt_speed

    # ---------------------------------
    # 3. 手先加速度
    # ---------------------------------

    # 加速区間で必要な手先加速度 [m/s^2]
    accel_distance = release_position - speed * margin_before

    if accel_distance <= 0.0:
        raise ValueError('加速に必要な距離が確保できません')

    accele = speed**2 / (2.0 * accel_distance)

    # ---------------------------------
    # 4. 逆運動学による関節角加速度
    # ---------------------------------

    tilt_accele = (
        -accele
        - link1 * np.sin(tilt) * tilt_speed**2
        - link2 * np.sin(tilt + elbow)
        * (tilt_speed + elbow_speed)**2
    ) / denominator

    elbow_accele = -2.0 * tilt_accele
    bend_accele = tilt_accele

    # ---------------------------------
    # 5. 関節角度の特異点チェック
    # ---------------------------------

    if abs(np.sin(elbow)) < np.sin(np.pi / 18.0):
        raise ValueError('肘の関節角が特異点に近づきすぎています')

    # ---------------------------------
    # 6. 加速・減速時間
    # ---------------------------------

    t_acc = speed / accele

    # ---------------------------------
    # 7. 投球フォームの角度を逆算
    # ---------------------------------

   # 肘の最小角度 [rad]
    elbow_min = -5*np.pi/6

   # 加速開始位置の肘角度
    start_elbow = elbow_min
   # そのときの肩角度と手首の曲げ角度
    start_tilt = -(np.pi / 2.0 + start_elbow / 2.0)
    start_bend = start_tilt
    print("\n========== START POSITION ==========")
    print(f"start_elbow = {start_elbow:.6f} rad ({np.degrees(start_elbow):.2f} deg)")
    print(f"start_ztilt  = {start_tilt:.6f} rad ({np.degrees(start_tilt):.2f} deg)")
    print(f"start_bend  = {start_bend:.6f} rad ({np.degrees(start_bend):.2f} deg)")
    print("====================================\n")
   # 加速開始時の肩から手先までの距離
    start_position = math.sqrt(
    link1**2 + link2**2
    + 2.0 * link1 * link2 * math.cos(start_elbow)
    )

# 加速に使える手先の移動距離
    accel_distance = release_position - start_position

    # ---------------------------------
    # 8. 減速終了時の角度
    # ---------------------------------

    t_dec = margin_after

    # 減速中は角速度を一定割合で0にする
    end_tilt = tilt + 0.5 * tilt_speed * t_dec
    end_elbow = elbow + 0.5 * elbow_speed * t_dec
    end_bend = bend + 0.5 * bend_speed * t_dec

    # ---------------------------------
    # 9. 軌道 points の作成
    # ---------------------------------

    points = [

        # 投球フォーム（加速開始）
        (
            0.0,
            start_tilt,
            start_elbow,
            start_bend,
            0.0,
            0.0,
            0.0,
        ),

        # 加速終了（一定速度になる）
        (
            t_acc,
            tilt - tilt_speed * margin_before,
            elbow - elbow_speed * margin_before,
            bend - bend_speed * margin_before,
            tilt_speed,
            elbow_speed,
            bend_speed,
        ),

        # リリース
        (
            t_acc + margin_before,
            tilt,
            elbow,
            bend,
            tilt_speed,
            elbow_speed,
            bend_speed,
        ),

        # 減速終了
        (
            t_acc + margin_before + t_dec,
            end_tilt,
            end_elbow,
            end_bend,
            0.0,
            0.0,
            0.0,
        ),
    ]

    release_time = t_acc + margin_before
    return SwingPlan(
        points=points,
        release_time=release_time,
        start=0.0,
        end=t_acc + margin_before + t_dec,
    )


def predict_landing(
    position,
    velocity,
    radius: float,
    surface_z: float = 0.0
):
    """ボールの飛行と床上での摩擦から停止位置を予測する.

    position: ボール中心位置 [m]
    velocity: ボール速度 [m/s]
    radius: ボール半径 [m]
    surface_z: 床の高さ [m]

    戻り値:
        停止位置 x, y [m]
    """

    p = np.asarray(position, dtype=float)
    v = np.asarray(velocity, dtype=float)

    if p.shape != (3,) or v.shape != (3,):
        raise ValueError('positionとvelocityは3次元ベクトルにしてください')

    # 床に接触するまでの高さ
    height = p[2] - (surface_z + radius)


    # ボールが床に接触するまでの時間
    t = (
        v[2] + np.sqrt(v[2]**2 + 2.0 * GRAVITY * height)
    ) / GRAVITY

    # 床に接触したときの水平位置
    landing_xy = p[:2] + v[:2] * t

    # 床に接触したときの水平速度
    landing_velocity = v[:2]

    horizontal_speed = np.linalg.norm(landing_velocity)

    # 水平方向の速度がほぼ0なら、その場で停止
    if horizontal_speed < 1e-8:
        return float(landing_xy[0]), float(landing_xy[1])

    # 摩擦による停止時間
    stop_time = horizontal_speed / (FRICTION * GRAVITY)

    # 摩擦による停止距離
    stop_xy = (
        landing_xy
        + 0.5 * landing_velocity * stop_time
    )

    return float(stop_xy[0]), float(stop_xy[1])