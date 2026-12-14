"""selection.py のテスト (ROS を起動せずに動く)."""

import math

import pytest
from boccia_interfaces.msg import Ball
from boccia_game.selection import (choose_ball, choose_game_target, choose_supply_ball, find_jack,
                                   point_segment_distance, throw_target, unplayed_balls)

TARGET = (0.35, 0.0)


def make_ball(type_, x, y, id_=0):
    ball = Ball()
    ball.type, ball.id = type_, id_
    ball.position.x, ball.position.y = x, y
    return ball


def choose(balls, picked_from=()):
    return choose_ball(balls, Ball.TYPE_RED, TARGET, list(picked_from),
                       done_radius=0.03, same_ball_radius=0.02)


def test_closest_to_robot_is_chosen():
    near = make_ball(Ball.TYPE_RED, 0.20, 0.05, 1)
    far = make_ball(Ball.TYPE_RED, 0.30, -0.15, 2)
    assert choose([far, near]) is near


def test_other_colors_and_jack_are_ignored():
    jack = make_ball(Ball.TYPE_JACK, 0.15, 0.0)
    blue = make_ball(Ball.TYPE_BLUE, 0.16, 0.0)
    red = make_ball(Ball.TYPE_RED, 0.30, 0.10)
    assert choose([jack, blue, red]) is red


def test_ball_already_at_target_is_skipped():
    done = make_ball(Ball.TYPE_RED, 0.36, 0.01)    # 目標から約 1.4 cm
    red = make_ball(Ball.TYPE_RED, 0.30, 0.10)
    assert choose([done, red]) is red


def test_previously_picked_position_is_skipped():
    # L0 のダミーデータのように、動かしたあとも同じ位置に見え続ける場合
    first = make_ball(Ball.TYPE_RED, 0.20, 0.05)
    second = make_ball(Ball.TYPE_RED, 0.30, -0.15)
    assert choose([first, second], picked_from=[(0.201, 0.049)]) is second


def test_none_when_no_candidate():
    assert choose([]) is None
    assert choose([make_ball(Ball.TYPE_BLUE, 0.2, 0.0)]) is None


def test_find_obstacle_near_target():
    from boccia_game.selection import find_obstacle
    moving = make_ball(Ball.TYPE_RED, 0.2, 0.0)
    other = make_ball(Ball.TYPE_RED, 0.35, -0.06)
    assert find_obstacle([moving, other], moving, [(0.35, -0.05)], 0.07) is other
    assert find_obstacle([moving, other], moving, [(0.35, 0.05)], 0.07) is None


def test_find_obstacle_along_push_path():
    from boccia_game.selection import find_obstacle
    moving = make_ball(Ball.TYPE_RED, 0.27, 0.13)
    other = make_ball(Ball.TYPE_RED, 0.35, -0.06)   # 押し出しの道筋から約 4 cm 横
    path = [(0.30, -0.017), (0.42, -0.02)]
    assert find_obstacle([moving, other], moving, path, 0.07) is other
    assert find_obstacle([moving, other], moving, path, 0.03) is None


def test_choose_supply_ball_and_throw_target():
    balls = [make_ball(Ball.TYPE_RED, 0.11, -0.30), make_ball(Ball.TYPE_RED, 0.30, 0.0),
             make_ball(Ball.TYPE_BLUE, 0.10, -0.30), make_ball(Ball.TYPE_JACK, 0.40, 0.0)]
    assert choose_supply_ball(balls, Ball.TYPE_RED, (0.10, -0.30), 0.05) is balls[0]
    assert choose_supply_ball(balls[1:], Ball.TYPE_RED, (0.10, -0.30), 0.05) is None
    assert find_jack(balls) is balls[3]
    assert throw_target((0.40, 0.0), 0.07) == pytest.approx((0.33, 0.0))
    x, y = throw_target((0.30, 0.40), 0.10)
    assert (x, y) == pytest.approx((0.24, 0.32))


COURT = (0.15, 0.55, -0.25, 0.25)
SUPPLY_AREA = (0.0, 0.25, -0.45, -0.26)


def test_unplayed_balls_are_in_supply_area_and_reachable():
    balls = [make_ball(Ball.TYPE_RED, 0.30, 0.0), make_ball(Ball.TYPE_RED, 0.10, -0.38),
             make_ball(Ball.TYPE_RED, 0.10, -0.30), make_ball(Ball.TYPE_BLUE, 0.10, -0.30),
             make_ball(Ball.TYPE_RED, 0.40, 0.27),      # 投げたあとコートの外に転がり出たボール
             make_ball(Ball.TYPE_RED, 0.24, -0.44)]     # 置き場の中だが届かない (根元から 0.50 m 以上)
    left = unplayed_balls(balls, Ball.TYPE_RED, SUPPLY_AREA, max_reach=0.48)
    assert left == [balls[2], balls[1]]           # 置き場の外・届かないもの・相手のものは除く。近い順


def test_game_target_in_front_of_jack():
    jack = make_ball(Ball.TYPE_JACK, 0.40, 0.0)
    assert choose_game_target((0.40, 0.0), [jack], 0.07, 0.07, COURT, (0.2, 0.5)) == pytest.approx((0.33, 0.0))


def test_game_target_goes_around_blocking_ball():
    blocker = make_ball(Ball.TYPE_BLUE, 0.33, 0.0)       # ジャックの手前をふさいでいる
    x, y = choose_game_target((0.40, 0.0), [blocker], 0.07, 0.07, COURT, (0.2, 0.5))
    assert math.hypot(x - 0.40, y) == pytest.approx(0.07)   # ジャックからの距離は同じ
    assert math.hypot(x - 0.33, y) >= 0.07 - 1e-6           # ふさいでいるボールからは離れる


def test_game_target_avoids_ball_on_rolling_path():
    # ジャックの手前 8.5 cm の点 (0.315) から、さらに 9 cm 手前 (ボールが落ちて転がってくる道筋) に別のボール
    on_path = make_ball(Ball.TYPE_BLUE, 0.225, 0.0)
    straight = choose_game_target((0.40, 0.0), [on_path], 0.085, 0.085, COURT, (0.2, 0.5))
    assert straight == pytest.approx((0.315, 0.0))              # 止まる位置だけ見れば空いている
    x, y = choose_game_target((0.40, 0.0), [on_path], 0.085, 0.085, COURT, (0.2, 0.5), roll=0.08)
    assert abs(y) > 0.03                                         # 道筋を見ると、横にずらす


def test_game_target_does_not_roll_over_jack():
    # ジャックの手前・横がふさがっていても、ジャックの奥 (道筋がジャックを通る) は選ばない
    jack = make_ball(Ball.TYPE_JACK, 0.40, 0.0)
    blockers = [make_ball(Ball.TYPE_BLUE, 0.40 + 0.085 * math.cos(math.radians(a)),
                          0.085 * math.sin(math.radians(a))) for a in (180, 150, 210, 120, 240, 90, 270)]
    x, y = choose_game_target((0.40, 0.0), [jack, *blockers], 0.085, 0.085, COURT, (0.2, 0.6), roll=0.08)
    assert math.hypot(x - 0.40, y) > 0.1            # 8.5 cm の円の上は無理なので、大きい円の上
    assert point_segment_distance((0.40, 0.0), (x - x / math.hypot(x, y) * 0.08,
                                                y - y / math.hypot(x, y) * 0.08), (x, y)) >= 0.085 - 1e-6


def test_game_target_respects_reach_and_court():
    # ジャックがコートの奥の端: 奥側の点はコートの外、手前の点は届かない
    assert choose_game_target((0.53, 0.0), [], 0.07, 0.07, COURT, (0.2, 0.40), rings=(1.0,)) is None


def test_choose_game_target_always_returns_a_target_when_crowded():
    from boccia_game.selection import choose_game_target, choose_game_target_always
    court = (0.6, 1.5, -0.5, 0.5)
    jack = (1.0, 0.0)
    # ジャックのまわりを球で囲む (どの方向も 8.5 cm 以内に球がある)
    balls = [make_ball(Ball.TYPE_JACK, *jack)] + [
        make_ball(Ball.TYPE_BLUE, 1.0 + 0.09 * math.cos(a), 0.09 * math.sin(a))
        for a in [i * math.pi / 6 for i in range(12)]]
    assert choose_game_target(jack, balls, 0.085, 0.085, court, (0.55, 1.4), roll=0.45) is None
    x, y, note = choose_game_target_always(jack, balls, 0.085, 0.085, court, (0.55, 1.4), roll=0.45)
    assert 0.55 <= math.hypot(x, y) <= 1.4
    assert note   # どうゆるめたかの説明がある
