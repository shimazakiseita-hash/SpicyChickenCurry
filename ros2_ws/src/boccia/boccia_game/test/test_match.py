"""match.py のテスト (ROS を起動せずに動く)."""

from boccia_interfaces.msg import Ball
from boccia_game.match import HUMAN, ROBOT, match_result, next_thrower

COURT = (0.15, 0.55, -0.25, 0.25)
RED, BLUE = Ball.TYPE_RED, Ball.TYPE_BLUE


def ball(type_, x, y):
    b = Ball()
    b.type = type_
    b.position.x, b.position.y = x, y
    return b


JACK = ball(Ball.TYPE_JACK, 0.40, 0.0)


def nxt(balls, robot_left=3, human_left=3, first=ROBOT, last=None, tie_tolerance=0.0):
    return next_thrower(balls, RED, BLUE, COURT, robot_left, human_left, first, last, tie_tolerance)


def test_first_two_throws_alternate():
    assert nxt([JACK]) == ROBOT
    # ロボットの 1 球目のあと: 人はまだ投げていない (コートに青が無い) ので人
    assert nxt([JACK, ball(RED, 0.35, 0.0)], robot_left=2, last=ROBOT) == HUMAN


def test_farther_side_throws_next():
    balls = [JACK, ball(RED, 0.35, 0.0), ball(BLUE, 0.30, 0.0)]   # 赤 5 cm、青 10 cm
    assert nxt(balls, 2, 2, last=HUMAN) == HUMAN
    balls = [JACK, ball(RED, 0.30, 0.0), ball(BLUE, 0.37, 0.0)]   # 赤 10 cm、青 3 cm
    assert nxt(balls, 2, 2, last=HUMAN) == ROBOT


def test_side_without_ball_on_court_throws():
    # 赤はコートの外 (置き場) にしかない → 赤が一番遠いとみなす
    balls = [JACK, ball(RED, 0.10, -0.30), ball(BLUE, 0.30, 0.0)]
    assert nxt(balls, 2, 2, last=ROBOT) == ROBOT


def test_tie_last_thrower_throws_again():
    balls = [JACK, ball(RED, 0.40, 0.05), ball(BLUE, 0.40, -0.05)]   # どちらも 5 cm
    assert nxt(balls, 2, 2, last=HUMAN) == HUMAN


def test_tie_tolerance():
    robot_ball = ball(RED, 0.40, 0.05)
    balls = [JACK, robot_ball, ball(BLUE, 0.40, -0.06)]
    assert nxt(balls, 2, 2, last=ROBOT, tie_tolerance=0.015) == ROBOT
    assert nxt(balls, 2, 2, last=ROBOT) == HUMAN

    balls = [JACK, robot_ball, ball(BLUE, 0.40, -0.07)]
    assert nxt(balls, 2, 2, last=ROBOT, tie_tolerance=0.015) == HUMAN
    assert match_result(balls, RED, BLUE, COURT) == (ROBOT, 1)


def test_one_side_out_of_balls():
    balls = [JACK, ball(RED, 0.30, 0.0), ball(BLUE, 0.37, 0.0)]   # 赤が遠いが、もう無い
    assert nxt(balls, 0, 2, last=HUMAN) == HUMAN
    assert nxt(balls, 0, 0, last=HUMAN) is None


def test_human_first():
    assert nxt([JACK], first=HUMAN) == HUMAN
    assert nxt([JACK, ball(BLUE, 0.35, 0.0)], human_left=2, first=HUMAN, last=HUMAN) == ROBOT


def test_match_result():
    balls = [JACK, ball(RED, 0.37, 0.0), ball(RED, 0.35, 0.0), ball(RED, 0.20, 0.0),
             ball(BLUE, 0.30, 0.0)]                                # 赤 3・5・20 cm、青 10 cm
    assert match_result(balls, RED, BLUE, COURT) == (ROBOT, 2)
    assert match_result([JACK, ball(BLUE, 0.38, 0.0), ball(RED, 0.30, 0.0)], RED, BLUE, COURT) == (HUMAN, 1)
    # コートの外のボールは数えない
    assert match_result([JACK, ball(RED, 0.10, -0.30)], RED, BLUE, COURT) == (None, 0)


def test_six_balls_per_team():
    balls = [JACK]
    remaining = {ROBOT: 6, HUMAN: 6}
    last = None
    # 赤の最も近い球を青が超せないので、青を使い切ってから赤が残りを投げる。
    for expected in [ROBOT, *([HUMAN] * 6), *([ROBOT] * 5)]:
        turn = nxt(balls, remaining[ROBOT], remaining[HUMAN], last=last)
        assert turn == expected
        remaining[turn] -= 1
        if turn == ROBOT:
            balls.append(ball(RED, 0.40, 0.02 + 0.01 * remaining[turn]))
        else:
            balls.append(ball(BLUE, 0.40, -0.10 - 0.01 * remaining[turn]))
        last = turn

    assert remaining == {ROBOT: 0, HUMAN: 0}
    assert nxt(balls, 0, 0, last=last) is None
    assert match_result(balls, RED, BLUE, COURT) == (ROBOT, 6)
