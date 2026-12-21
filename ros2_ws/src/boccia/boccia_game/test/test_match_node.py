"""試合のサービスと投球の返事を、ROS を起動せずに確かめる."""
from concurrent.futures import Future
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml
from boccia_interfaces.action import ThrowBall
from boccia_interfaces.msg import Ball
from boccia_manipulation import targeting
from builtin_interfaces.msg import Time
from geometry_msgs.msg import Point
from std_srvs.srv import Trigger

from boccia_game.match_node import MatchNode, aim_ranges
from boccia_game.selection import choose_game_target_always


def entry(style, distance, speed=1.0, tilt=0.0):
    return targeting.TableEntry(style, tilt, speed, distance, 0.0, 0.0, 1)


class FakeMatch(MatchNode):
    def __init__(self, table):
        self.params = {
            'style_mode': 'auto', 'throw_styles': ['overhand', 'pendulum', 'sidearm'],
            'throw_style': 'overhand', 'throw_table': str(table),
            'robot_first': True, 'robot_balls': 6, 'human_balls': 6,
            'look_timeout': 60.0, 'throw_goal_timeout': 10.0, 'throw_result_timeout': 120.0,
            'jack_standoff': 0.085, 'game_clearance': 0.085, 'throw_roll': 0.45,
            'ensure_all_styles': True, 'settle_time': 1.0,
            'style_near_threshold': 0.95,
        }
        self.phase = 'idle'
        self.match_id = 0
        self.waiting_for = self.timer = self.throw_goal = None
        self.goal_pending = False
        self.deadline_clock = object()
        self.use_look = True
        self.strategy = 'rule'
        self.court_rect = (0.6, 1.5, -0.5, 0.5)
        self.look_reply = Future()
        self.look_client = SimpleNamespace(
            service_is_ready=lambda: True, call_async=lambda request: self.look_reply)
        self.goal_reply = Future()
        self.goals = []
        self.throw_client = SimpleNamespace(
            server_is_ready=lambda: True, send_goal_async=self.send_goal)
        self.target_pub = SimpleNamespace(publish=lambda point: None)

    def send_goal(self, goal):
        self.goals.append(goal)
        return self.goal_reply

    def get_parameter(self, name):
        return SimpleNamespace(value=self.params[name])

    def get_clock(self):
        return SimpleNamespace(now=lambda: SimpleNamespace(to_msg=Time))

    def get_logger(self):
        return SimpleNamespace(info=lambda msg: None, warning=lambda msg: None)

    def publish_state(self):
        pass

    def say(self, text):
        self.message = text

    def create_timer(self, delay, callback, **kwargs):
        return SimpleNamespace(delay=delay, fire=callback, cancel=lambda: None)

    def destroy_timer(self, timer):
        pass

    def start(self):
        return self.on_start(None, Trigger.Response())

    def stop(self):
        return self.on_stop(None, Trigger.Response())


def write_table(path, entries):
    path.write_text(yaml.safe_dump({'entries': [vars(e) for e in entries]}))


@pytest.fixture
def match(tmp_path):
    table = tmp_path / 'throw_table_real.yaml'
    write_table(table, [entry('overhand', 0.8), entry('overhand', 1.3, 2.0)])
    return FakeMatch(table)


def test_stop_waits_for_look_reply(match):
    assert match.start().success
    assert match.timer.delay == 60.0
    assert match.stop().success
    assert match.phase == 'stopping'
    assert match.waiting_for == 'look'
    assert not match.start().success
    match.look_reply.set_result(Trigger.Response(success=True))
    assert match.phase == 'idle'
    assert match.timer is None


@pytest.mark.parametrize('table', [None, 'entries: [', 'entries: 42', 'entries: []',
                                  [entry('sidearm', 1.0)],
                                  [entry('overhand', 0.8), entry('overhand', 0.8, 2.0)],
                                  [entry('overhand', 0.8), entry('overhand', 1.0, tilt=0.2)]])
def test_start_rejects_unusable_table(match, table):
    path = Path(match.params['throw_table'])
    path.unlink()
    if isinstance(table, str):
        path.write_text(table)
    elif table is not None:
        write_table(path, table)
    response = match.start()
    assert not response.success
    assert str(path) in response.message
    assert 'real_throw_sweep' in response.message
    assert 'make_throw_table' in response.message
    assert match.phase == 'idle'


def test_start_checks_selected_style(match):
    match.params['style_mode'] = 'pendulum'
    assert not match.start().success


def test_aim_ranges_keep_gaps_and_require_two_samples():
    entries = [entry('overhand', 0.6), entry('overhand', 0.8, 2.0),
               entry('overhand', 1.0, tilt=0.2), entry('overhand', 1.2, 2.0, tilt=0.2),
               entry('pendulum', 1.4), entry('sidearm', -0.4), entry('sidearm', 0.5, 2.0)]
    ranges = aim_ranges(entries, ('overhand', 'pendulum', 'sidearm'))
    assert ranges['overhand'] == [(0.6, 0.8), (1.0, 1.2)]
    assert ranges['pendulum'] == []
    lo, hi = ranges['sidearm'][0]
    assert lo > targeting.SIDEARM_RADIUS
    assert targeting.aim(entries, lo, 0.0, ('sidearm',)) is not None
    assert targeting.aim(entries, hi, 0.0, ('sidearm',)) is not None


def test_last_resort_stays_in_reach():
    court = (0.6, 1.5, -0.5, 0.5)
    args = ((1.4, 0.0), [], 0.085, 0.085, court)
    x, y, _ = choose_game_target_always(*args, (0.7, 0.8))
    assert (x, y) == (0.8, 0.0)
    assert choose_game_target_always(*args, (0.2, 0.4)) is None


@pytest.mark.parametrize('ensure, throws, expected', [
    (True, 5, 'pendulum'),
    (False, 5, 'overhand'),
    (True, 1, 'pendulum'),
])
def test_auto_unused_style(match, ensure, throws, expected):
    write_table(Path(match.params['throw_table']), [
        entry('overhand', 1.0), entry('overhand', 1.4, 2.0),
        entry('pendulum', 0.7), entry('pendulum', 0.9, 2.0),
    ])
    match.params['ensure_all_styles'] = ensure
    assert match.start().success
    match.look_reply.set_result(Trigger.Response(success=True))
    match.clear_timer()
    match.match.update(robot_throws=throws, used_styles={'overhand'})
    ball = Ball(diameter=0.075)
    jack = Ball(type=Ball.TYPE_JACK, position=Point(x=1.2))
    match.robot_throw([ball, jack], ball, jack, float('inf'))
    goal, = match.goals
    assert match.throw_style == expected
    assert targeting.aim(match.throw_entries, goal.target.x, goal.target.y, (expected,))
    if expected == 'pendulum':
        assert match.style_reason == 'まだ見せていない投げ方: ジャックの手前にふわっと置く下投げ'
    assert match.match['used_styles'] == {'overhand'}
    result = Future()
    result.set_result(SimpleNamespace(result=ThrowBall.Result(success=True)))
    match.on_throw_done(result)
    assert match.match['used_styles'] == {'overhand', expected}


def test_auto_first_three_throws(match):
    write_table(Path(match.params['throw_table']), [
        entry('overhand', 1.0), entry('overhand', 1.4, 2.0),
        entry('sidearm', 0.6), entry('sidearm', 0.8, 2.0),
        entry('pendulum', 0.7), entry('pendulum', 0.9, 2.0),
    ])
    match.params['throw_styles'] = ['sidearm', 'pendulum', 'overhand']
    assert match.start().success
    match.look_reply.set_result(Trigger.Response(success=True))
    ball = Ball(diameter=0.075)
    jack = Ball(type=Ball.TYPE_JACK, position=Point(x=1.2))
    for expected in ('overhand', 'pendulum', 'sidearm', 'overhand'):
        match.clear_timer()
        match.robot_throw([ball, jack], ball, jack, float('inf'))
        assert match.throw_style == expected
        if expected == 'overhand':
            assert match.style_reason == '遠いので上投げ'
        result = Future()
        result.set_result(SimpleNamespace(result=ThrowBall.Result(success=True)))
        match.on_throw_done(result)


def test_rotate_skips_unreachable_style_on_later_turn(match):
    write_table(Path(match.params['throw_table']), [
        entry('sidearm', 0.1),  # この投げ方では補間できない
        entry('overhand', 0.8), entry('overhand', 1.3, 2.0),
        entry('pendulum', 0.1), entry('pendulum', 0.2, 2.0),
    ])
    match.params['style_mode'] = 'rotate'
    assert match.start().success
    match.look_reply.set_result(Trigger.Response(success=True))
    match.clear_timer()
    match.match.update(robot_throws=2, rotate_skip=2)
    ball = Ball(diameter=0.075)
    jack = Ball(type=Ball.TYPE_JACK, position=Point(x=1.0))
    match.robot_throw([ball, jack], ball, jack, float('inf'))
    goal, = match.goals
    assert goal.style == ThrowBall.Goal.STYLE_OVERHAND
    assert targeting.aim(match.throw_entries, goal.target.x, goal.target.y, ('overhand',))


@pytest.mark.parametrize('stopping', [False, True])
@pytest.mark.parametrize(('operation', 'timeout'), [('look', 60.0), ('goal', 10.0), ('result', 120.0)])
def test_arm_timeout_pauses_and_late_reply_is_ignored(match, operation, timeout, stopping):
    assert match.start().success
    result = Future()
    cancellations = []
    handle = SimpleNamespace(
        accepted=True, get_result_async=lambda: result,
        cancel_goal_async=lambda: cancellations.append(True))
    if operation != 'look':
        match.look_reply.set_result(Trigger.Response(success=True))
        match.clear_timer()
        match.send_throw([], Ball(), (1.0, 0.0), float('inf'), (0.9, 0.0),
                         '', False, 'overhand', '上投げ')
        if operation == 'result':
            match.goal_reply.set_result(handle)

    timer = match.timer
    assert timer.delay == timeout
    if stopping:
        assert match.stop().success
        assert match.phase == 'stopping'
        assert match.timer is timer
    timer.fire()
    assert match.phase == 'paused'
    assert 'アームの状態が分からない' in match.pause_reason
    assert '時間切れ' in match.pause_reason
    assert not match.start().success
    assert match.timer is None
    if operation == 'look':
        match.look_reply.set_result(Trigger.Response(success=True))
    elif operation == 'goal':
        match.goal_reply.set_result(handle)
        assert cancellations == [True]
    else:
        result.set_result(SimpleNamespace(result=ThrowBall.Result(success=True)))
        assert cancellations
    assert match.phase == 'paused'
    assert match.match['robot_throws'] == 0


def test_remembers_jack_when_it_is_not_seen(match):
    def ball(kind, x, y):
        b = Ball(type=kind, confidence=1.0)
        b.position.x, b.position.y = x, y
        return b

    match.match = {'robot_throws': 0}
    match.balls = SimpleNamespace(balls=[ball(Ball.TYPE_JACK, 1.0, 0.0), ball(Ball.TYPE_RED, 0.9, 0.0)])
    assert [b.type for b in match.seen_balls()] == [Ball.TYPE_JACK, Ball.TYPE_RED]
    # 次に見たときはジャックが見えない → 最後に見た位置のジャックを足す
    match.balls = SimpleNamespace(balls=[ball(Ball.TYPE_RED, 0.9, 0.0), ball(Ball.TYPE_BLUE, 1.1, 0.0)])
    seen = match.seen_balls()
    jacks = [b for b in seen if b.type == Ball.TYPE_JACK]
    assert len(jacks) == 1 and jacks[0].position.x == pytest.approx(1.0)
    # 試合の外 (match が None) では足さない
    match.match = None
    assert all(b.type != Ball.TYPE_JACK for b in match.seen_balls())
