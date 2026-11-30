"""ロボット vs 人の試合のルール (ROS に依存しない関数だけを置く. match_node.py が使う).

ボッチャのルール (1 エンド分):
  1. ジャックを置く (この試合では人が手で置く)
  2. 先攻が 1 球、後攻が 1 球投げる
  3. そのあとは、ジャックに一番近いボールが遠い側 (負けている側) が次を投げる.
     コートの中にボールが 1 個も無い側は、一番遠いとみなす.
     両側の一番近いボールが同じ距離なら、最後に投げた側がもう一度投げる.
  4. 片方の手持ちが無くなったら、もう片方が残りを全部投げる
  5. 全部投げ終わったら、ジャックに近い側の勝ち.
     得点 = 勝った側のボールのうち、負けた側の一番近いボールより近いものの数
"""

import math

from boccia_interfaces.msg import Ball

from boccia_game.scoring import find_jack, horizontal_distance
from boccia_game.selection import inside_rect

ROBOT = 'robot'
HUMAN = 'human'


def closest_distance(balls: list[Ball], team_type: int, court: tuple[float, float, float, float]) -> float:
    """コートの中にある team_type のボールのうち、ジャックに一番近いものの距離. 無ければ inf."""
    jack = find_jack(balls)
    if jack is None:
        return math.inf
    distances = [horizontal_distance(jack, b) for b in balls
                 if b.type == team_type and inside_rect(b.position.x, b.position.y, court)]
    return min(distances, default=math.inf)


def next_thrower(balls: list[Ball], robot_type: int, human_type: int,
                 court: tuple[float, float, float, float], robot_left: int, human_left: int,
                 first: str, last: str | None, tie_tolerance: float = 0.0) -> str | None:
    """次に投げる側 (ROBOT / HUMAN). 両方とも投げ終わっていれば None.

    robot_left, human_left: まだ投げていないボールの数
    first: 先攻 (最初の 1 球を投げる側)、last: 最後に投げた側 (まだ誰も投げていなければ None)
    tie_tolerance: 同じ距離として扱う差 [m]
    """
    if robot_left <= 0 and human_left <= 0:
        return None
    if robot_left <= 0:
        return HUMAN
    if human_left <= 0:
        return ROBOT
    if last is None:
        return first
    second = HUMAN if first == ROBOT else ROBOT
    robot_d = closest_distance(balls, robot_type, court)
    human_d = closest_distance(balls, human_type, court)
    if math.isinf(robot_d) and math.isinf(human_d):
        # 2 球目 (後攻の最初の 1 球) か、両方ともコートの外に出てしまったとき
        return second if last == first else first
    if abs(robot_d - human_d) <= tie_tolerance:
        return last
    if robot_d > human_d:
        return ROBOT
    if human_d > robot_d:
        return HUMAN
    return last


def match_result(balls: list[Ball], robot_type: int, human_type: int,
                 court: tuple[float, float, float, float]) -> tuple[str | None, int]:
    """(勝った側, 得点). ジャックが無い・どちらもコートにボールが無い・同じ距離なら (None, 0)."""
    jack = find_jack(balls)
    if jack is None:
        return None, 0

    def distances(team_type):
        return sorted(horizontal_distance(jack, b) for b in balls
                      if b.type == team_type and inside_rect(b.position.x, b.position.y, court))
    robot, human = distances(robot_type), distances(human_type)
    robot_best = robot[0] if robot else math.inf
    human_best = human[0] if human else math.inf
    if robot_best == human_best:
        return None, 0
    if robot_best < human_best:
        return ROBOT, sum(d < human_best for d in robot)
    return HUMAN, sum(d < robot_best for d in human)
