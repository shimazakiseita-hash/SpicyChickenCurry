"""狙って投げるための計算 (ROS に依存しない関数だけを置く).

「この位置に落としたい」から、投げ方・振る速さ・離す角度・向きを決める.

考え方:
  投げる向き (根元の旋回) を変えても、腕全体が根元の軸のまわりに回るだけなので、
  落ちる位置も同じ角度だけ回る. そこで向き 0 で投げたときにボールが止まった位置を
  「前への距離 forward」「横のずれ side (左がプラス)」として実際に測り、表 (throw_table.yaml) にしておく.

  1. 目標までの距離 D に届く振る速さを、表の中の 2 つの速さの間を直線で補間して求める
     (投げ方・離す角度ごとに、速さと距離の関係を使う)
  2. 横のずれの分だけ向きを回して、目標の方向に落ちるようにする
  3. 届く候補がいくつかあれば、ばらつき (spread) が一番小さいものを選ぶ

表は Gazebo や実機で throw_sweep を使って測り、make_throw_table で作る (README 参照).
予想 (放物線の計算) ではなく実測を使うので、指が開く遅れなどによる毎回同じ向きのずれや、
落ちてから転がる分も自然に入る (表は普通「止まった位置」で作る. make_throw_table の --position).
"""

import math
from dataclasses import dataclass
from itertools import groupby

import yaml

# Gazebo の机から投げるときの、根元からボールを離す位置までの距離 [m].
SIDEARM_RADIUS = 0.59

STYLES = ('overhand', 'underhand', 'roll', 'pendulum', 'sidearm')


@dataclass
class TableEntry:
    """向き 0 で投げたときの結果 (同じ条件で何回か投げた平均. 位置は止まった位置か、最初に落ちた位置)."""

    style: str            # 上投げ / 下投げ / 転がし / 振り子投げ
    release_tilt: float   # 離す角度 [rad]
    speed: float          # 振る速さ [rad/s]
    forward: float        # 位置の x の平均 [m] (base_link)
    side: float           # 位置の y の平均 [m]
    spread: float         # 平均からのずれの二乗平均 [m] (ばらつき)
    count: int            # 何回投げたか

    @property
    def reach(self) -> float:
        """根元から落ちた位置までの距離."""
        return math.hypot(self.forward, self.side)

    @property
    def offset_angle(self) -> float:
        """落ちた位置が、投げた向きから何 rad 左にずれるか."""
        return math.atan2(self.side, self.forward)


@dataclass
class Aim:
    style: str
    release_tilt: float
    speed: float
    direction: float      # 投げる向き [rad]
    spread: float         # 予想されるばらつき [m]


def load_table(path: str) -> list[TableEntry]:
    with open(path) as f:
        data = yaml.safe_load(f) or {}
    return [TableEntry(**e) for e in data.get('entries') or []]


def curves(entries: list[TableEntry], styles=STYLES):
    """投げ方・離す角度ごとに、速さの順に並べた表 [(style, release_tilt, [entry, ...]), ...]."""
    key = lambda e: (e.style, e.release_tilt)  # noqa: E731
    selected = sorted((e for e in entries if e.style in styles), key=key)
    return [(style, tilt, sorted(group, key=lambda e: e.speed))
            for (style, tilt), group in groupby(selected, key=key)]


def reach_range(entries: list[TableEntry], styles=STYLES, *, sidearm_radius=SIDEARM_RADIUS):
    """届く距離の範囲 (最小, 最大) [m]. 表が空なら None."""
    reaches = [math.hypot(e.forward, sidearm_radius) if e.style == 'sidearm' else e.reach
               for e in entries if e.style in styles]
    return (min(reaches), max(reaches)) if reaches else None


def aim(entries: list[TableEntry], target_x: float, target_y: float, styles=STYLES, *,
        sidearm_radius=SIDEARM_RADIUS) -> Aim | None:
    """目標 (base_link の x, y) に落とす投げ方. 表のどの範囲にも入らなければ None.

    表の外に伸ばして (外挿して) 使うことはしない. 測っていない速さは、関節の可動範囲を
    超えたり、思ったように飛ばなかったりするかもしれないため.
    """
    distance = math.hypot(target_x, target_y)
    bearing = math.atan2(target_y, target_x)
    candidates = []
    for style, tilt, curve in curves(entries, styles):
        if style == 'sidearm':
            tangent = sidearm_tangent(target_x, target_y, sidearm_radius)
            if tangent is None:
                continue
            direction, length = tangent
            # 表の forward は、離す位置から接線の向きに進んだ距離.
            distances = [e.forward for e in curve]
        else:
            direction, length = bearing, distance
            distances = [e.reach for e in curve]
        for a, b, start, end in zip(curve, curve[1:], distances, distances[1:]):
            if start == end or not min(start, end) - 1e-12 <= length <= max(start, end) + 1e-12:
                continue
            t = max(0.0, min(1.0, (length - start) / (end - start)))
            lerp = lambda u, v: u + (v - u) * t  # noqa: E731
            heading = direction if style == 'sidearm' else direction - lerp(a.offset_angle, b.offset_angle)
            candidates.append(Aim(style, tilt, lerp(a.speed, b.speed), heading, lerp(a.spread, b.spread)))
    if not candidates:
        return None
    return min(candidates, key=lambda c: (c.spread, c.speed))


def sidearm_tangent(target_x, target_y, radius):
    """離す位置から目標への接線の向きと長さを返す."""
    distance = math.hypot(target_x, target_y)
    if not math.isfinite(distance) or distance <= radius:
        return None
    # 接線の長さ L について、根元からの距離は sqrt(L² + radius²).
    # 向き 0 なら落下位置は (L, -radius) なので、ずれの角度を足す.
    length = math.sqrt((distance - radius) * (distance + radius))
    direction = math.atan2(target_y, target_x) + math.atan2(radius, length)
    return math.remainder(direction, math.tau), length


def aim_sidearm(target_x, target_y, radius, flight_time):
    """離す位置から目標への接線を求め、落下時間から根元の角速度を出す."""
    tangent = sidearm_tangent(target_x, target_y, radius)
    if tangent is None:
        return None
    direction, length = tangent
    return direction, length / (radius * flight_time)


def make_entries(rows, position: str = 'final') -> list[TableEntry]:
    """throw_sweep の記録 (1 回 = 1 つの dict) から表を作る.

    position: 'final' = 止まった位置 (final_x, final_y) / 'landing' = 最初に台に触れた位置.

    向き 0 以外で投げた記録は、その向きの分だけ回し戻して使う.
    成功して指定の位置が測れた回だけを使い、条件 (投げ方・離す角度・速さ) ごとに平均する.
    """
    groups = {}
    for r in rows:
        if r['success'] not in (True, 'True') or r.get('status', 'ok') != 'ok':
            continue
        if abs(float(r.get('lead') or 0.0)) > 1e-9:
            continue   # 指を開く指令を早めた試験 (release_lead) は、狙うときには使わないので除く
        d = float(r.get('direction') or 0.0)
        x, y = float(r[f'{position}_x']), float(r[f'{position}_y'])
        if math.isnan(x) or math.isnan(y):
            continue
        forward = x * math.cos(d) + y * math.sin(d)
        side = -x * math.sin(d) + y * math.cos(d)
        key = (r['style'], round(float(r['release_tilt']), 4), round(float(r['speed']), 4))
        groups.setdefault(key, []).append((forward, side))
    entries = []
    for (style, tilt, speed), points in sorted(groups.items()):
        n = len(points)
        f = sum(p[0] for p in points) / n
        s = sum(p[1] for p in points) / n
        spread = math.sqrt(sum((p[0] - f) ** 2 + (p[1] - s) ** 2 for p in points) / n)
        entries.append(TableEntry(style, tilt, speed, round(f, 4), round(s, 4), round(spread, 4), n))
    return entries
