"""手首のカメラで見たボールの位置をまとめる (ROS に依存しない関数だけを置く).

手首のカメラは一度にコートの一部しか見えないので、見る姿勢を何か所か回る.
それぞれの姿勢で何枚か撮った検出結果を、同じ種類で近くにあるものどうし「同じボール」としてまとめ、
位置は中央値にする. 何回かに 1 回しか見つからないものは、見間違いとして捨てる.
"""

from dataclasses import dataclass

import numpy as np


@dataclass
class Seen:
    """1 枚の画像で検出した 1 個のボール."""

    kind: int           # Ball.TYPE_*
    x: float
    y: float
    z: float
    pose: int = 0       # どの見る姿勢で見たか


def merge_sightings(sightings: list[Seen], frames_per_pose: dict[int, int], same_radius: float,
                    min_fraction: float, report: list | None = None) -> list[Seen]:
    """検出結果を 1 個ずつのボールにまとめる.

    frames_per_pose: {見る姿勢の番号: その姿勢で処理した画像の枚数}
    same_radius:     これより近ければ同じボールとみなす [m]
    min_fraction:    そのボールを見つけた姿勢で、これ以上の割合の画像に写っていなければ捨てる
    report:          リストを渡すと、まとめた候補ごとの (種類, x, y, 写った割合, 件数, 採ったか) を入れる (調整用)
    """
    groups: list[list[Seen]] = []
    for s in sightings:
        for group in groups:
            cx = np.median([g.x for g in group])
            cy = np.median([g.y for g in group])
            if group[0].kind == s.kind and np.hypot(s.x - cx, s.y - cy) <= same_radius:
                group.append(s)
                break
        else:
            groups.append([s])
    balls = []
    for group in groups:
        best = max(sum(g.pose == pose for g in group) / max(frames, 1)
                   for pose, frames in frames_per_pose.items())
        if report is not None:
            report.append((group[0].kind, float(np.median([g.x for g in group])), float(np.median([g.y for g in group])),
                           best, len(group), best >= min_fraction))
        if best < min_fraction:
            continue
        balls.append(Seen(group[0].kind, float(np.median([g.x for g in group])),
                          float(np.median([g.y for g in group])),
                          float(np.median([g.z for g in group]))))
    return balls
