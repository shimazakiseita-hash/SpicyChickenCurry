"""投球の計算 (ROS や MoveIt に依存しない部分. テストしやすくするため分けている).

一番簡単な投げ方: 肩の上下の関節 (tilt) だけを、後ろ (プラス) から前 (マイナス) へ振る.
振り方は「止まった状態 → 一定の角加速度で加速 → 一定の速さ → 減速して止まる」.
指を開く角度 (release_tilt) は、必ず一定の速さの区間の中に入るようにする.
"""

from dataclasses import dataclass

import numpy as np

GRAVITY = 9.81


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
