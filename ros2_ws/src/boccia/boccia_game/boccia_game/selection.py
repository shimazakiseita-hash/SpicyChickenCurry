"""次に動かすボールを選ぶ (ROS ノードから切り離して、テストしやすくしている)."""

import math

from boccia_interfaces.msg import Ball


def distance_xy(ax: float, ay: float, bx: float, by: float) -> float:
    return math.hypot(ax - bx, ay - by)


def choose_ball(balls: list[Ball], team_type: int, target: tuple[float, float],
                picked_from: list[tuple[float, float]], done_radius: float,
                same_ball_radius: float) -> Ball | None:
    """自分のチームのボールから、次に動かすものを 1 個選ぶ (無ければ None).

    除外するもの:
      - すでに目標の近く (done_radius 以内) にあるボール
      - 前に拾い上げた位置 (picked_from) の近く (same_ball_radius 以内) にあるボール.
        検出結果が更新されない場合 (L0 のダミーデータなど) に、同じボールを何度も選ばないため
    残りの中から、ロボットの根元 (base_link の原点) に一番近いものを選ぶ (腕を伸ばす距離が短く確実).
    """
    candidates = []
    for ball in balls:
        if ball.type != team_type:
            continue
        x, y = ball.position.x, ball.position.y
        if distance_xy(x, y, *target) <= done_radius:
            continue
        if any(distance_xy(x, y, px, py) <= same_ball_radius for px, py in picked_from):
            continue
        candidates.append(ball)
    if not candidates:
        return None
    return min(candidates, key=lambda b: math.hypot(b.position.x, b.position.y))


def point_segment_distance(p: tuple[float, float], a: tuple[float, float],
                           b: tuple[float, float]) -> float:
    """点 p と線分 ab の距離."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    length2 = dx * dx + dy * dy
    t = 0.0 if length2 == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / length2))
    return distance_xy(p[0], p[1], ax + t * dx, ay + t * dy)


def find_obstacle(balls: list[Ball], moving: Ball, path: list[tuple[float, float]],
                  clearance: float) -> Ball | None:
    """手やボールが通る道筋 path (折れ線) に、clearance より近い他のボールがあれば返す.

    アーム (MoveIt) は他のボールの位置を知らないので、置く場所や押し出す道筋が他のボールに
    近いと、手でそのボールを弾いてしまう. その前に試合進行の側で止めるために使う.
    """
    for ball in balls:
        if ball is moving:
            continue
        p = (ball.position.x, ball.position.y)
        segments = list(zip(path, path[1:])) or [(path[0], path[0])]
        if any(point_segment_distance(p, a, b) < clearance for a, b in segments):
            return ball
    return None


def choose_supply_ball(balls: list[Ball], team_type: int, supply: tuple[float, float],
                       radius: float) -> Ball | None:
    """投げるボール: ボール置き場 (supply) から radius 以内にある自分のボールのうち、一番近いもの."""
    near = [b for b in balls if b.type == team_type
            and distance_xy(b.position.x, b.position.y, *supply) <= radius]
    return min(near, key=lambda b: distance_xy(b.position.x, b.position.y, *supply), default=None)


def find_jack(balls: list[Ball]) -> Ball | None:
    return next((b for b in balls if b.type == Ball.TYPE_JACK), None)


def throw_target(jack: tuple[float, float], standoff: float) -> tuple[float, float]:
    """ジャックを狙うときの目標: ジャックからロボット側へ standoff だけ手前.

    ジャックそのものを狙うと、当たってジャックを弾いてしまうので、少し手前に落とす
    (ボールの直径くらい手前なら、うまくいけばジャックのすぐ前に止まる).
    """
    norm = max(math.hypot(*jack), 1e-6)
    return jack[0] - jack[0] / norm * standoff, jack[1] - jack[1] / norm * standoff


def inside_rect(x: float, y: float, rect: tuple[float, float, float, float], margin: float = 0.0) -> bool:
    """(x, y) が長方形 rect = (x0, x1, y0, y1) の内側 (各辺から margin 以上内側) にあるか."""
    x0, x1, y0, y1 = rect
    return x0 + margin <= x <= x1 - margin and y0 + margin <= y <= y1 - margin


def unplayed_balls(balls: list[Ball], team_type: int, supply_area: tuple[float, float, float, float],
                   max_reach: float) -> list[Ball]:
    """まだ投げていない自分のボール: ボール置き場の範囲 supply_area の中にあって、
    アームが届く (根元から max_reach 以内) もの.

    「コートの外にあるもの」にしないのは、投げたあとコートの外に転がり出たボールを、
    また拾いに行ってしまうため. 根元に近い順に並べる (腕を伸ばす距離が短く確実).
    """
    left = [b for b in balls if b.type == team_type
            and inside_rect(b.position.x, b.position.y, supply_area)
            and math.hypot(b.position.x, b.position.y) <= max_reach]
    return sorted(left, key=lambda b: math.hypot(b.position.x, b.position.y))


def choose_game_target(jack: tuple[float, float], balls: list[Ball], standoff: float,
                       clearance: float, court: tuple[float, float, float, float],
                       reach: tuple[float, float], court_margin: float = 0.04, roll: float = 0.0,
                       angles_deg=(0, 30, -30, 60, -60, 90, -90, 120, -120, 150, -150, 180),
                       rings=(1.0, 1.5, 2.0), can_aim=None):
    """試合で次に狙う位置. 見つからなければ None.

    ジャックのまわり standoff の距離の点を、ロボット側 (角度 0) から順に回して調べ、最初に条件を満たす点を返す.
      - コートの中 (縁から court_margin 以上内側)
      - 根元からの距離が、投げて届く範囲 reach = (最小, 最大) の中
      - 落ちてから止まるまでの道筋 (目標から根元の側へ roll [m] の線分) が、他のボールの中心から
        clearance 以上、ジャックの中心から standoff 以上離れている
        (投げたボールは目標の手前に落ちて、転がって止まる. 道筋に他のボールがあると当たって両方動く)
    standoff の円の上に無ければ、standoff × rings の、もっと大きな円の上でも探す
    (ジャックのすぐ近くがふさがっていても、なるべく近くに投げるため).
    """
    jx, jy = jack
    norm = max(math.hypot(jx, jy), 1e-6)
    toward_robot = math.atan2(-jy / norm, -jx / norm)
    for ring in rings:
        radius = standoff * ring
        for a in angles_deg:
            angle = toward_robot + math.radians(a)
            x, y = jx + radius * math.cos(angle), jy + radius * math.sin(angle)
            if not inside_rect(x, y, court, court_margin):
                continue
            dist = math.hypot(x, y)
            if dist == 0 or not reach[0] <= dist <= reach[1]:
                continue
            if can_aim is not None and not can_aim(x, y):
                continue
            landing = (x - x / dist * roll, y - y / dist * roll)

            def blocked(b):
                limit = standoff if b.type == Ball.TYPE_JACK else clearance
                d = point_segment_distance((b.position.x, b.position.y), landing, (x, y))
                return d < limit - 1e-6
            if any(blocked(b) for b in balls):
                continue
            return x, y
    return None


# 狙いを必ず 1 つ決めるための、条件のゆるめ方 (順に試す). (説明, clearance の倍率, 道筋を見るか)
FALLBACK_LEVELS = (
    ('', 1.0, True),
    ('混んでいるので、ほかの球との間を詰めて狙う。', 0.5, True),
    ('混んでいるので、球に当たってもよいとして狙う。', 0.5, False),
)


def choose_game_target_always(jack, balls, standoff, clearance, court, reach, roll=0.0, court_margin=0.04, can_aim=None):
    """choose_game_target の条件を少しずつゆるめて、狙いを探す. (x, y, 説明)、届く場所が無ければ None.

    本物のボッチャでは盤面が混んでいても必ず投げるので、見つからないときは
    (1) ほかの球との間を半分にする (2) 落ちてから止まるまでの道筋を気にしない (当てて押してもよい)
    (3) ジャックそのものを狙う (届く範囲・コートの中に収める) の順にゆるめる.
    """
    for note, scale, use_path in FALLBACK_LEVELS:
        point = choose_game_target(jack, balls, standoff, clearance * scale, court, reach,
                                   court_margin=court_margin, roll=roll if use_path else 0.0,
                                   can_aim=can_aim)
        if point is not None:
            return point[0], point[1], note
    # (3) ジャックを狙う. 根元から見たジャックの向きの線の上で、届く範囲とコートの中に収める
    jx, jy = jack
    dist = math.hypot(jx, jy)
    if dist == 0:
        return None
    x0, x1, y0, y1 = court
    for d in sorted({min(max(dist, reach[0]), reach[1]), reach[0], reach[1]}, key=lambda d: abs(d - dist)):
        x, y = jx / dist * d, jy / dist * d
        if (x0 <= x <= x1 and y0 <= y <= y1
                and (can_aim is None or can_aim(x, y))):
            return x, y, 'ほかに狙える場所が無いので、ジャックを狙う。'
    return None
