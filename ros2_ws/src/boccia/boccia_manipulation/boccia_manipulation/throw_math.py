"""投球の計算 (ROS や MoveIt に依存しない部分. テストしやすくするため分けている).

振りはどの投げ方でも、肩の上下の関節 (elbow) を後ろ (プラス) から前 (マイナス) へ動かす.
振り方は「止まった状態 → 一定の角加速度で加速 → 一定の速さ → 減速して止まる」.
指を開く角度 (release_elbow) は、必ず一定の速さの区間の中に入るようにする.

投げ方 (ThrowStyle):
  上投げ: 腕をまっすぐ上に伸ばし、肩だけを振る (肘は 0 のまま)
  下投げ: 腕をまっすぐ下に伸ばし、肘だけ振る
        多分そのまま使えない？  (肘 = elbow_ref + elbow_ratio × (elbow_ref - elbow)). 手が下から前上へ振り上がる
"""
from dataclasses import dataclass

import numpy as np

GRAVITY = 9.81

PAN_JOINT = 'crane_x7_shoulder_fixed_part_pan_joint'
ELBOW_JOINT = 'crane_x7_upper_arm_revolute_part_rotate_joint'
WRIST_BEND_JOINT = 'crane_x7_lower_arm_revolute_part_joint'
WRIST_JOINT = 'crane_x7_wrist_joint'
@dataclass
class ThrowStyle:
    """投げ方. 肘 (elbow) の角度から、ほかの関節の角度が決まる."""

    bend: float               # 手首の曲げ [rad] (手のひらがボールを後ろから押す向きにする)
    wrist: float              # 手首の回転 [rad] (指が投げる向きと直角に開くようにする)
    elbow_ref: float = 0.0
    swing_elbow_ref: float = 0.0
    elbow_ratio: float = 0.0

    def elbow(self, swing_elbow: float) -> float:
        return self.elbow_ref + self.elbow_ratio * (
            self.swing_elbow_ref - swing_elbow
        )


def throw_joint_angles(style: ThrowStyle, direction: float, elbow: float) -> dict[str, float]:
     """投げる姿勢の関節角. 書いていない関節 (上腕・前腕のねじり) は 0."""
     return {PAN_JOINT: direction,ELBOW_JOINT: style.elbow(elbow),
            WRIST_BEND_JOINT: style.bend,WRIST_JOINT: style.wrist}


@dataclass
class SwingPlan:
    points: list[tuple[float, float, float]]   # (時刻 [s], elbow [rad], elbow の角速度 [rad/s])
    release_time: float                        # 振り始めから指を開くまでの時間 [s]
    start_elbow: float
    end_elbow: float


def plan_swing(speed: float, release_elbow: float, accel: float,
               margin_before: float = 0.1, margin_after: float = 0.15) -> SwingPlan:
    """一定の速さ speed [rad/s] で release_elbow を通る振りを作る.

    加速が終わってから release_elbow まで margin_before [rad]、
    release_elbow から減速を始めるまで margin_after [rad] の余裕をとる.
    elbow は減っていく向き (後ろ → 前) に動く.
    """
    if speed <= 0 or accel <= 0:
        raise ValueError('speed と accel は正の値にしてください')
    t_acc = speed / accel                    # 加速 (減速) にかかる時間
    d_acc = speed * t_acc / 2                # 加速 (減速) の間に動く角度
    start = release_elbow + margin_before + d_acc
    cruise_start = start - d_acc
    cruise_end = release_elbow - margin_after
    t_cruise = (cruise_start - cruise_end) / speed
    end = cruise_end - d_acc
    points = [
        (0.0, start, 0.0),
        (t_acc, cruise_start, -speed),
        (t_acc + t_cruise, cruise_end, -speed),
        (2 * t_acc + t_cruise, end, 0.0),
    ]
    release_time = t_acc + (cruise_start - release_elbow) / speed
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
