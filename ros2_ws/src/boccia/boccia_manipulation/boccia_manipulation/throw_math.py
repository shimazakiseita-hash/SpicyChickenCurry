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
    tilt: float,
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
    # (時刻, tilt, elbow, bend, tilt速度, elbow速度, bend速度)

    release_time: float
    # ボールを離す時刻 [s]

    start: float
    # 軌道開始時刻 [s]

    end: float
    # 軌道終了時刻 [s]


def plan_swing(
    release_position: float,
    speed: float,
    margin_before: float = 0.1,
    margin_after: float = 0.15,
) -> SwingPlan:
    """投球フォームから加速・リリース・減速までの軌道を作る.

    speed:
        リリース時の手先速度 [m/s]

    margin_before:
        最高速度に達してからリリースするまでの時間 [s]

    margin_after:
        リリース後に減速する時間 [s]
    """
    values = (release_position, speed, margin_before, margin_after)
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError('投球条件に有限でない値が含まれています')
    if release_position <= 0.0:
        raise ValueError('release_position は 0 より大きくしてください')
    if speed <= 0.0:
        raise ValueError('speed は 0 より大きくしてください')
    if margin_before < 0.0 or margin_after <= 0.0:
        raise ValueError(
            'margin_before は0以上、margin_after は0より大きくしてください'
        )

    # ---------------------------------
    # 1. 逆運動学：リリース時の関節角度
    # ---------------------------------
    cos_elbow = (
        release_position**2 - link1**2 - link2**2
    ) / (2.0 * link1 * link2)

    if not -1.0 <= cos_elbow <= 1.0:
        raise ValueError('release_positionがリンクの可動範囲外です')

    elbow_magnitude = math.acos(cos_elbow)
    tilt = -(math.pi / 2.0 - elbow_magnitude / 2.0)
    elbow = -elbow_magnitude
    bend = tilt

    print("\n========== IK CALCULATION ==========")
    print(f"release_position = {release_position:.6f} m")
    print(f"cos_elbow        = {math.cos(elbow):.6f}")
    print(
        f"elbow            = {elbow:.6f} rad "
        f"({math.degrees(elbow):.2f} deg)"
    )
    print(
        f"tilt             = {tilt:.6f} rad "
        f"({math.degrees(tilt):.2f} deg)"
    )
    print(
        f"bend             = {bend:.6f} rad "
        f"({math.degrees(bend):.2f} deg)"
    )
    print("====================================\n")

    # ---------------------------------
    # 2. 逆ヤコビアンによる関節角速度
    # ---------------------------------
    denominator = (
        link1 * math.cos(tilt)
        - link2 * math.cos(tilt + elbow)
    )

    if abs(denominator) < 1e-8:
        raise ValueError('速度計算で特異点に近づいています')

    tilt_speed = speed / denominator
    elbow_speed = -2.0 * tilt_speed

    # WRIST_BEND_JOINT は tilt と同じ角度・角速度で動かす設計.
    bend_speed = tilt_speed

    # ---------------------------------
    # 3. 加速開始姿勢と加速距離
    # ---------------------------------
    elbow_min = -5.0 * math.pi / 6.0
    start_elbow = elbow_min
    start_tilt = -(math.pi / 2.0 + start_elbow / 2.0)
    start_bend = start_tilt

    start_position = math.sqrt(
        link1**2
        + link2**2
        + 2.0 * link1 * link2 * math.cos(start_elbow)
    )

    # リリース位置までの移動距離から、
    # 最高速度で進む区間 (speed * margin_before) を差し引く.
    accel_distance = (
        release_position - start_position - speed * margin_before
    )

    if not math.isfinite(accel_distance) or accel_distance <= 0.0:
        raise ValueError(
            '加速に必要な距離が確保できません。'
            'release_position、speed、margin_beforeを確認してください'
        )

    # 静止から一定加速度で speed に到達する a = v^2 / (2s).
    hand_acceleration = speed**2 / (2.0 * accel_distance)
    t_acc = speed / hand_acceleration

    if not math.isfinite(t_acc) or t_acc <= 0.0:
        raise ValueError('加速時間を正しく計算できません')

    # ---------------------------------
    # 4. 逆運動学による関節角加速度
    # ---------------------------------
    tilt_acceleration = (
        -hand_acceleration
        - link1 * math.sin(tilt) * tilt_speed**2
        - link2
        * math.sin(tilt + elbow)
        * (tilt_speed + elbow_speed) ** 2
    ) / denominator

    elbow_acceleration = -2.0 * tilt_acceleration
    bend_acceleration = tilt_acceleration

    # ---------------------------------
    # 5. 関節角度の特異点チェック
    # ---------------------------------
    if abs(math.sin(elbow)) < math.sin(math.pi / 18.0):
        raise ValueError('肘の関節角が特異点に近づきすぎています')

    # ---------------------------------
    # 6. 加速開始姿勢の確認ログ
    # ---------------------------------
    print("\n========== START POSITION ==========")
    print(
        f"start_elbow = {start_elbow:.6f} rad "
        f"({math.degrees(start_elbow):.2f} deg)"
    )
    print(
        f"start_tilt  = {start_tilt:.6f} rad "
        f"({math.degrees(start_tilt):.2f} deg)"
    )
    print(
        f"start_bend  = {start_bend:.6f} rad "
        f"({math.degrees(start_bend):.2f} deg)"
    )
    print(f"start_position = {start_position:.6f} m")
    print(f"accel_distance = {accel_distance:.6f} m")
    print(f"hand_acceleration = {hand_acceleration:.6f} m/s^2")
    print(f"t_acc = {t_acc:.6f} s")
    print("====================================\n")

    # ---------------------------------
    # 7. 減速終了時の角度
    # ---------------------------------
    t_dec = margin_after

    end_tilt = tilt + 0.5 * tilt_speed * t_dec
    end_elbow = elbow + 0.5 * elbow_speed * t_dec
    end_bend = bend + 0.5 * bend_speed * t_dec

    # ---------------------------------
    # 8. 軌道 points の作成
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
    surface_z: float = 0.0,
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
    print("\n========== PREDICT LANDING DEBUG ==========")
    print(f"position       = {p}")
    print(f"velocity       = {v}")
    print(f"radius         = {radius}")
    print(f"surface_z      = {surface_z}")
    if p.shape != (3,) or v.shape != (3,):
        raise ValueError('positionとvelocityは3次元ベクトルにしてください')

    if not np.all(np.isfinite(p)) or not np.all(np.isfinite(v)):
        raise ValueError('positionとvelocityに有限でない値があります')

    if not math.isfinite(float(radius)) or radius <= 0.0:
        raise ValueError('radius は有限の正の値にしてください')

    if not math.isfinite(float(surface_z)):
        raise ValueError('surface_z は有限値にしてください')

    # 床に接触するまでの高さ.
    height = float(p[2] - (surface_z + radius))

    if not math.isfinite(height) or height < 0.0:
        raise ValueError(
        #    '離す位置が台より低いか、ボール中心高さの計算値が不正です'
        )
    # z(t) = height + vz*t - 0.5*g*t^2 = 0 の正の解.
    discriminant = float(v[2] ** 2 + 2.0 * GRAVITY * height)

    if not math.isfinite(discriminant) or discriminant < 0.0:
        raise ValueError('着地時間の計算値が不正です')

    t = (
        float(v[2]) + math.sqrt(discriminant)
    ) / GRAVITY

    if not math.isfinite(t) or t < 0.0:
        raise ValueError('着地時間が有限の非負値ではありません')

    landing_xy = p[:2] + v[:2] * t
    landing_velocity = v[:2]

    horizontal_speed = float(np.linalg.norm(landing_velocity))

    if not math.isfinite(horizontal_speed):
        raise ValueError('着地時の水平速度が不正です')

    if horizontal_speed < 1e-8:
        return float(landing_xy[0]), float(landing_xy[1])

    # 摩擦による停止時間・停止距離.
    stop_time = horizontal_speed / (FRICTION * GRAVITY)
    stop_xy = landing_xy + 0.5 * landing_velocity * stop_time

    if not np.all(np.isfinite(stop_xy)):
        raise ValueError('摩擦を含む停止位置の計算結果が不正です')

    return float(stop_xy[0]), float(stop_xy[1])