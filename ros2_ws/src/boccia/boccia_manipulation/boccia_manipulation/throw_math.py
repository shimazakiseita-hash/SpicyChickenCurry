"""投球の計算 (ROS や MoveIt に依存しない部分. テストしやすくするため分けている).

振りはどの投げ方でも、肩の上下の関節 (tilt) を後ろ (プラス) から前 (マイナス) へ動かす.
振り方は「止まった状態 → 一定の角加速度で加速 → 一定の速さ → 減速して止まる」.
指を開く角度 (release_tilt) は、必ず一定の速さの区間の中に入るようにする.

投げ方 (ThrowStyle):
  上投げ: 腕をほぼまっすぐ上に伸ばし、肩だけを振る (肘は少し曲げたまま動かさない)
  下投げ: 肘を曲げて手を低くし、肩が前に倒れるのに合わせて肘を伸ばす
          (肘 = elbow_ref + elbow_ratio × (tilt_ref - tilt)). 手が下から前上へ振り上がる
"""

from dataclasses import dataclass

import numpy as np

GRAVITY = 9.81

PAN_JOINT = 'crane_x7_shoulder_fixed_part_pan_joint'
TILT_JOINT = 'crane_x7_shoulder_revolute_part_tilt_joint'
ELBOW_JOINT = 'crane_x7_upper_arm_revolute_part_rotate_joint'
WRIST_BEND_JOINT = 'crane_x7_lower_arm_revolute_part_joint'
WRIST_JOINT = 'crane_x7_wrist_joint'


@dataclass
class ThrowStyle:
    """投げ方. 肩 (tilt) の角度から、ほかの関節の角度が決まる."""

    bend: float               # 手首の曲げ [rad] (手のひらがボールを後ろから押す向きにする)
    wrist: float              # 手首の回転 [rad] (指が投げる向きと直角に開くようにする)
    elbow_ref: float = 0.0    # tilt = tilt_ref のときの肘の角度 [rad]
    tilt_ref: float = 0.0
    elbow_ratio: float = 0.0  # 肩が 1 rad 前に倒れるあいだに肘が伸びる角度 [rad] (0 なら肘は動かない)

    def elbow(self, tilt: float) -> float:
        return self.elbow_ref + self.elbow_ratio * (self.tilt_ref - tilt)


def throw_joint_angles(style: ThrowStyle, direction: float, tilt: float) -> dict[str, float]:
    """投げる姿勢の関節角. 書いていない関節 (上腕・前腕のねじり) は 0."""
    return {PAN_JOINT: direction, TILT_JOINT: tilt, ELBOW_JOINT: style.elbow(tilt),
            WRIST_BEND_JOINT: style.bend, WRIST_JOINT: style.wrist}


@dataclass
class SwingPlan:
    points: list[tuple[float, float, float]]   # (時刻 [s], tilt [rad], tilt の角速度 [rad/s])
    release_time: float                        # 振り始めから指を開くまでの時間 [s]
    start_tilt: float
    end_tilt: float


def plan_swing(speed: float, release_tilt: float, accel: float,
               margin_before: float = 0.1, margin_after: float = 0.15) -> SwingPlan:
    """一定の速さ speed [rad/s] で release_tilt を通る振りを作る.

    加速が終わってから release_tilt まで margin_before [rad]、
    release_tilt から減速を始めるまで margin_after [rad] の余裕をとる.
    tilt は減っていく向き (後ろ → 前) に動く.
    """
    if speed <= 0 or accel <= 0:
        raise ValueError('speed と accel は正の値にしてください')
    t_acc = speed / accel                    # 加速 (減速) にかかる時間
    d_acc = speed * t_acc / 2                # 加速 (減速) の間に動く角度
    start = release_tilt + margin_before + d_acc
    cruise_start = start - d_acc
    cruise_end = release_tilt - margin_after
    t_cruise = (cruise_start - cruise_end) / speed
    end = cruise_end - d_acc
    points = [
        (0.0, start, 0.0),
        (t_acc, cruise_start, -speed),
        (t_acc + t_cruise, cruise_end, -speed),
        (2 * t_acc + t_cruise, end, 0.0),
    ]
    release_time = t_acc + (cruise_start - release_tilt) / speed
    return SwingPlan(points, release_time, start, end)


def predict_landing(position, velocity, radius: float, surface_z: float = 0.0):
    """離した瞬間のボールの中心の位置・速度から、台に落ちる位置 (中心の x, y) を放物線で求める.

    空気抵抗は無視する. ボールの下が台に着く (中心の高さ = surface_z + radius) 時刻を解く.
    """
    p = np.asarray(position, dtype=float)
    v = np.asarray(velocity, dtype=float)
    height = p[2] - (surface_z + radius)
    if height < 0:
        raise ValueError('離す位置が台より低くなっています')
    t = (v[2] + np.sqrt(v[2] ** 2 + 2 * GRAVITY * height)) / GRAVITY
    return p[0] + v[0] * t, p[1] + v[1] * t
