"""ロボット vs 人の試合 (1 エンド) を進めるノード. ルールの判断は match.py.

使い方:
  1. ジャックをコートに置き、ロボットのボール (court.yaml の team_color) をボール置き場に並べる
  2. ros2 service call /boccia/start_match std_srvs/srv/Trigger
  3. 「人の番です」と出たら (/boccia/match_status、ログ)、人がボールを 1 個投げて、
     ros2 service call /boccia/human_done std_srvs/srv/Trigger
  4. 全部投げ終わると、勝った側と得点を出す. /boccia/stop_match で途中で止める

ロボットの番:
  見に行って (use_look: true なら /boccia/look) ボールの位置を確かめ、
  selection.choose_game_target で狙う位置を決めて、ThrowBall (aim: true) で投げる.
  人の番が終わったときも、まず見に行ってから次を決める.

GUI (match_gui) 用に、状態を /boccia/match_state (JSON) と /boccia/match_status (文字列)、
ロボットが狙う位置を /boccia/match_target (geometry_msgs/PointStamped) に出す.

ロボットの残りのボールの数は、robot_balls から数えた投球を引く.
人の残りのボールの数は human_balls から、/boccia/human_done のたびに 1 個ずつ減らす.
"""

import json
import math
from pathlib import Path

import rclpy
import yaml
from ament_index_python.packages import get_package_share_directory
from boccia_interfaces.action import ThrowBall
from boccia_interfaces.msg import Ball, BallArray
from boccia_manipulation import targeting
from geometry_msgs.msg import PointStamped
from rclpy.action import ActionClient
from rclpy.clock import Clock, ClockType
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import String
from std_srvs.srv import Trigger

from boccia_game.match import HUMAN, ROBOT, closest_distance, match_result, next_thrower
from boccia_game.selection import choose_game_target, choose_game_target_always, find_jack, inside_rect, unplayed_balls
from boccia_game.strategy_policy import act, action_to_target, build_observation, load_policy

from boccia_game.style_selection import choose_style

THROW_STYLES = ('overhand', 'pendulum', 'sidearm')
STYLES = {'auto': ThrowBall.Goal.STYLE_AUTO, 'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND, 'pendulum': ThrowBall.Goal.STYLE_PENDULUM,
          'sidearm': ThrowBall.Goal.STYLE_SIDEARM, 'roll': ThrowBall.Goal.STYLE_ROLL}
STYLE_DESCRIPTIONS = {
    'pendulum': 'ジャックの手前にふわっと置く下投げ',
    'sidearm': '横から回り込むサイドスロー',
    'overhand': '遠くまで届く上投げ',
}
NAMES = {ROBOT: 'ロボット', HUMAN: '人'}


def aim_ranges(entries, styles):
    """離す角度が同じ測定点の間で補間できる距離を、投げ方ごとに集める."""
    ranges = {style: [] for style in styles}
    for style, _, curve in targeting.curves(entries, styles):
        sidearm = style == 'sidearm'
        distances = [entry.forward if sidearm else entry.reach for entry in curve]
        for start, end in zip(distances, distances[1:]):
            lo, hi = sorted((start, end))
            if lo == hi or hi <= 0:
                continue
            if sidearm:
                radius = targeting.SIDEARM_RADIUS
                lo = math.hypot(max(0.0, lo), radius)
                hi = math.hypot(hi, radius)
                # 離す位置と同じ距離では接線を計算できない.
                lo = max(lo, math.nextafter(radius, math.inf))
            ranges[style].append((lo, hi))
    return ranges


class MatchNode(Node):

    def __init__(self):
        super().__init__('match')
        policy_path = Path(get_package_share_directory('boccia_game')) / 'policies/strategy_v1.npz'
        for name, default in [
            ('court_config', ''),
            ('tie_tolerance', 0.015),    # 同じ距離として扱う差 [m]
            ('robot_first', True),       # ロボットが先攻
            ('use_look', True),          # 手首のカメラ: 毎回 /boccia/look で見に行く
            ('use_supply_slots', True),  # 置き場のボールは court.yaml の supply_slots から順に取る (カメラで探さない)
            ('throw_style', 'overhand'), # 実機では下投げで肘が過負荷になったので、上投げにしている
            ('throw_styles', list(THROW_STYLES)),
            ('style_mode', 'auto'),   # auto (状況で選ぶ) / rotate (順番に使う、発表用) / overhand / pendulum / sidearm
            ('ensure_all_styles', True),
            ('style_near_threshold', 0.95),
            ('throw_table', 'throw_table.yaml'),
            ('look_timeout', 60.0),
            ('throw_goal_timeout', 10.0),
            ('throw_result_timeout', 120.0),
            ('settle_time', 3.0),        # 投げたあと、ボールが止まるまで待つ時間 [s]
            ('strategy', 'rule'),
            ('strategy_policy', str(policy_path)),
            # 狙う位置の決め方 (game_manager と同じ意味)
            ('jack_standoff', 0.085), ('game_clearance', 0.085), ('throw_roll', 0.08),
            ('pick_max_reach', 0.50),
        ]:
            self.declare_parameter(name, default)
        path = self.get_parameter('court_config').value
        if not path:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(path) as f:
            self.court = yaml.safe_load(f)
        self.balls_per_team = self.court['balls_per_team']
        self.declare_parameter('robot_balls', self.balls_per_team)
        self.declare_parameter('human_balls', self.balls_per_team)
        c, a = self.court['court'], self.court['supply_area']
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'],
                           c['origin']['y'], c['origin']['y'] + c['width'])
        self.supply_rect = (a['x_min'], a['x_max'], a['y_min'], a['y_max'])
        red = self.court['team_color'] == 'red'
        self.robot_type = Ball.TYPE_RED if red else Ball.TYPE_BLUE
        self.human_type = Ball.TYPE_BLUE if red else Ball.TYPE_RED
        self.strategy = self.get_parameter('strategy').value
        if self.strategy not in ('rule', 'learned'):
            raise ValueError('strategy には rule または learned を指定してください')
        self.strategy_policy = None
        if self.strategy == 'learned':
            self.strategy_policy = load_policy(
                self.get_parameter('strategy_policy').value, balls_per_side=self.balls_per_team)

        self.balls = None          # 最後に見たボール (BallArray)
        self.match = None
        self.match_id = 0
        self.phase = 'idle'
        self.turn = None
        self.pause_reason = None
        self.target = None
        self.target_reason = None
        self.throw_style = None
        self.style_reason = None
        self.can_count_throw = False
        self.goal_pending = False
        self.throw_goal = None
        self.waiting_for = None    # 'look' / 'throw' / 'human' / 'settle' (何を待っているか)
        self.timer = None
        self.deadline_clock = Clock(clock_type=ClockType.STEADY_TIME)
        self.use_look = self.get_parameter('use_look').value
        if self.use_look:
            self.create_subscription(
                BallArray, '/boccia/seen_balls', self.on_balls,
                QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
            self.look_client = self.create_client(Trigger, '/boccia/look')
        else:
            self.create_subscription(BallArray, '/boccia/balls', self.on_balls, 10)
        self.throw_client = ActionClient(self, ThrowBall, '/boccia/throw_ball')
        self.status_pub = self.create_publisher(
            String, '/boccia/match_status', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.state_pub = self.create_publisher(
            String, '/boccia/match_state', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.target_pub = self.create_publisher(
            PointStamped, '/boccia/match_target', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.create_service(Trigger, '/boccia/start_match', self.on_start)
        self.create_service(Trigger, '/boccia/human_done', self.on_human_done)
        self.create_service(Trigger, '/boccia/stop_match', self.on_stop)
        self.create_service(Trigger, '/boccia/match_resume', self.on_resume)
        self.create_service(Trigger, '/boccia/match_count_throw', self.on_count_throw)
        self.say('試合の準備ができました (/boccia/start_match で始める)')

    def on_balls(self, msg: BallArray):
        self.balls = msg

    def seen_balls(self):
        """見えているボール. 試合中にジャックが見えないときは、最後に見たジャックを足す.

        白いジャックは床の色に近く、影やほかの球の陰で見失いやすい. 一度見つけたジャックは、
        その試合の間は覚えておき、見えなかったときは最後に見た位置にあるとみなす.
        """
        balls = list(self.balls.balls) if self.balls else []
        if self.match is None:
            return balls
        jack = find_jack(balls)
        if jack is not None:
            self.match['last_jack'] = jack
        elif self.match.get('last_jack') is not None:
            balls.append(self.match['last_jack'])
        return balls

    def publish_state(self):
        balls = self.seen_balls() if self.match is not None else []
        robot_best = closest_distance(balls, self.robot_type, self.court_rect)
        human_best = closest_distance(balls, self.human_type, self.court_rect)
        leader, points = match_result(balls, self.robot_type, self.human_type, self.court_rect)
        match = self.match or {}
        state = {
            'match_id': self.match_id,
            'phase': self.phase,
            'turn': self.turn,
            'waiting_for': self.waiting_for,
            'robot_left': self.robot_left if self.match is not None else 0,
            'human_left': match.get('human_left', 0),
            'robot_best': robot_best if math.isfinite(robot_best) else None,
            'human_best': human_best if math.isfinite(human_best) else None,
            'leader': leader,
            'points': points,
            'message': self.message,
            'pause_reason': self.pause_reason,
            'target': self.target,
            'target_reason': self.target_reason,
            'throw_style': self.throw_style,
            'style_reason': self.style_reason,
            'strategy': self.strategy,
            'robot_throws': match.get('robot_throws', 0),
        }
        self.state_pub.publish(String(data=json.dumps(state, ensure_ascii=False)))

    @property
    def robot_left(self):
        return self.match['robot_balls'] - self.match['robot_throws']

    def say(self, text):
        self.message = text
        self.get_logger().info(text)
        self.status_pub.publish(String(data=text))
        self.publish_state()

    # ---- サービス ----

    def on_start(self, request, response):
        response.success = False
        if self.phase == 'stopping':
            response.message = '試合を止めています'
        elif self.phase in ('running', 'paused'):
            response.message = '試合中です (/boccia/stop_match で止める)'
        elif not self.throw_client.server_is_ready():
            response.message = 'ThrowBall アクションサーバ (/boccia/throw_ball) が起動していません'
        else:
            error = self.prepare_throw_table()
            if error:
                response.message = error
                self.say(error)
                return response
            first = ROBOT if self.get_parameter('robot_first').value else HUMAN
            self.match = {'human_left': self.get_parameter('human_balls').value, 'last': None,
                          'first': first, 'robot_throws': 0, 'used_styles': set(),
                          'robot_balls': self.get_parameter('robot_balls').value}
            self.match_id += 1
            self.phase = 'running'
            response.success = True
            response.message = f'試合を始めます (先攻: {NAMES[first]})'
            self.say(response.message)
            self.look_then_step()
        return response

    def on_human_done(self, request, response):
        response.success = self.phase == 'running' and self.waiting_for == HUMAN
        if not response.success:
            response.message = '今は人の番ではありません'
            return response
        self.match['human_left'] -= 1
        self.match['last'] = HUMAN
        self.waiting_for = None
        self.turn = None
        response.message = f'受け付けました (人の残り {self.match["human_left"]} 個)'
        self.say(response.message)
        self.look_then_step()
        return response

    def on_stop(self, request, response):
        response.success = self.phase in ('running', 'paused', 'stopping')
        if not response.success:
            response.message = '試合中ではありません'
            return response
        if self.phase != 'stopping':
            looking = self.waiting_for == 'look'
            throwing = self.throw_goal is not None or self.goal_pending
            if not looking and not throwing:
                self.clear_timer()
            self.turn = None
            self.waiting_for = None
            self.pause_reason = None
            self.can_count_throw = False
            self.phase = 'stopping'
            if looking or throwing:
                self.waiting_for = 'look' if looking else 'throw'
                self.say('試合を止めています')
                if self.throw_goal is not None:
                    self.cancel_throw()
            else:
                self.finish_stop()
        response.message = self.message
        return response

    def cancel_throw(self):
        try:
            self.throw_goal.cancel_goal_async()
        except Exception as exc:
            self.get_logger().warning(f'投球を止める依頼を出せませんでした: {exc}')

    def finish_stop(self):
        self.phase = 'idle'
        self.match = None
        self.waiting_for = None
        self.target = None
        self.target_reason = None
        self.throw_style = None
        self.style_reason = None
        self.say('試合を止めました')

    def on_resume(self, request, response):
        return self.resume(response, count_throw=False)

    def on_count_throw(self, request, response):
        return self.resume(response, count_throw=True)

    def resume(self, response, count_throw):
        response.success = False
        if self.phase != 'paused':
            response.message = '試合は一時停止中ではありません'
            return response
        if count_throw and not self.can_count_throw:
            response.message = '数えられる投球はありません'
            return response
        if count_throw:
            self.count_robot_throw()
        self.can_count_throw = False
        self.phase = 'running'
        self.pause_reason = None
        self.turn = None
        self.target = None
        self.target_reason = None
        self.throw_style = None
        self.style_reason = None
        response.success = True
        response.message = '投球を 1 球数えて再開します' if count_throw else '試合を再開します'
        self.say(response.message)
        self.look_then_step()
        return response

    # ---- 試合の進行 ----

    def clear_timer(self):
        if self.timer is not None:
            self.timer.cancel()
            self.destroy_timer(self.timer)
            self.timer = None

    def after(self, delay, callback):
        """delay [s] 後に 1 回だけ callback を呼ぶ."""
        if delay <= 0:
            callback()
            return
        match_id = self.match_id

        def fire():
            if match_id != self.match_id or self.phase != 'running' or self.timer is not timer:
                return
            self.clear_timer()
            callback()

        timer = self.create_timer(delay, fire)
        self.timer = timer

    def wait_for_arm(self, future, timeout_param, operation, callback, on_late=None):
        # シミュレーションが止まっていても、返事の期限は進める.
        def expired():
            if self.timer is not timer:
                return
            self.clear_timer()
            if self.throw_goal is not None:
                self.cancel_throw()
            self.throw_goal = None
            self.goal_pending = False
            self.pause(f'アームの状態が分からないため一時停止しました ({operation}の返事が時間切れです)。'
                       'アームの状態を確かめてください')

        def done(reply):
            if self.timer is not timer:
                if on_late is not None:
                    on_late(reply)
                return
            self.clear_timer()
            callback(reply)

        timeout = self.get_parameter(timeout_param).value
        timer = self.create_timer(timeout, expired, clock=self.deadline_clock)
        self.timer = timer
        future.add_done_callback(done)

    def look_then_step(self):
        """見に行ってから (手首のカメラのとき)、次に投げる側を決める."""
        if not self.use_look:
            self.step()
            return
        if not self.look_client.service_is_ready():
            self.pause('見に行くのに失敗しました (/boccia/look サービスが起動していません)')
            return
        self.waiting_for = 'look'
        self.publish_state()
        try:
            future = self.look_client.call_async(Trigger.Request())
        except Exception as exc:
            self.pause(f'見に行くのに失敗しました: {exc}')
            return
        self.wait_for_arm(future, 'look_timeout', '見に行く依頼', self.on_look_done)

    def on_look_done(self, future):
        if self.phase == 'stopping':
            self.finish_stop()
            return
        try:
            result = future.result()
        except Exception as exc:
            self.pause(f'見に行くのに失敗しました: {exc}')
            return
        if not result.success:
            self.pause(f'見に行くのに失敗しました: {result.message}')
            return
        self.waiting_for = 'settle'
        self.after(0.3, self.step)   # 見た結果のトピックが届くのを少し待つ

    def step(self):
        """次に投げる側を決めて、ロボットなら投げる・人なら待つ. 両方投げ終わったら終わる."""
        if self.phase != 'running':
            return
        self.waiting_for = None
        self.turn = None
        self.target = None
        self.target_reason = None
        self.throw_style = None
        self.style_reason = None
        seen_jack = self.balls is not None and find_jack(list(self.balls.balls)) is not None
        balls = self.seen_balls()
        jack = find_jack(balls)
        if jack is None:
            self.pause('ジャックボールが見つかりません')
            return
        if not seen_jack:
            self.get_logger().warn(
                f'ジャックが見えないので、最後に見た位置 ({jack.position.x:.3f}, {jack.position.y:.3f}) を使います')
        if not inside_rect(jack.position.x, jack.position.y, self.court_rect):
            self.pause('ジャックがコートの外です。ジャックをコートの中央に戻して再開')
            return
        slots = self.court.get('supply_slots') if self.get_parameter('use_supply_slots').value else None
        if slots:
            # 置き場のボールは決まった位置から順に取る. カメラで見えた置き場のボールは使わず、まだ投げていない位置のボールに置き換える
            def slot_ball(x, y):
                b = Ball(type=self.robot_type, confidence=1.0)
                b.position.x, b.position.y, b.position.z = float(x), float(y), self.court['ball']['diameter'] / 2
                b.diameter = self.court['ball']['diameter']
                return b
            remaining = [slot_ball(x, y) for x, y in slots[self.match['robot_throws']:self.match['robot_balls']]]
            balls = [b for b in balls if not (b.type == self.robot_type
                                              and inside_rect(b.position.x, b.position.y, self.supply_rect))] + remaining
            available = remaining[:1]
            visible_count = len(remaining)
        else:
            available = unplayed_balls(balls, self.robot_type, self.supply_rect,
                                       self.get_parameter('pick_max_reach').value)
            visible_count = sum(b.type == self.robot_type
                                and inside_rect(b.position.x, b.position.y, self.supply_rect)
                                for b in balls)
        robot_left = self.robot_left
        if visible_count != robot_left:
            self.get_logger().warning(
                f'置き場に見えるロボットのボールは {visible_count} 個、台帳の残りは {robot_left} 個です')
        m = self.match
        who = next_thrower(balls, self.robot_type, self.human_type, self.court_rect,
                           robot_left, m['human_left'], m['first'], m['last'],
                           tie_tolerance=self.get_parameter('tie_tolerance').value)
        robot_d = closest_distance(balls, self.robot_type, self.court_rect)
        human_d = closest_distance(balls, self.human_type, self.court_rect)
        self.get_logger().info(
            f'ジャックまでの一番近い距離: ロボット {robot_d * 100:.1f} cm、人 {human_d * 100:.1f} cm '
            f'(残り ロボット {robot_left}、人 {m["human_left"]})')
        self.turn = who
        if who is None:
            self.finish('両方とも投げ終わりました')
        elif who == HUMAN:
            self.waiting_for = HUMAN
            self.say(f'人の番です (残り {m["human_left"]} 個). 投げたら /boccia/human_done を呼んでください')
        elif visible_count == 0:
            self.pause('ロボットの残りのボールが置き場に見つかりません')
        elif not available:
            self.pause('置き場にアームが届くボールがありません')
        else:
            self.robot_throw(balls, available[0], jack, human_d)

    def prepare_throw_table(self):
        mode = self.get_parameter('style_mode').value
        styles = self.get_parameter('throw_styles').value if mode in ('auto', 'rotate') else [mode]
        if any(style not in THROW_STYLES for style in styles):
            return '投げ方は overhand・pendulum・sidearm から指定してください'
        config = Path(get_package_share_directory('boccia_manipulation')) / 'config'
        path = config / (self.get_parameter('throw_table').value or 'throw_table.yaml')
        try:
            entries = targeting.load_table(path)
            if any(not all(math.isfinite(value) for value in
                           (entry.release_tilt, entry.speed, entry.forward, entry.side, entry.spread))
                   for entry in entries):
                raise ValueError('投球の記録に使えない値があります')
            ranges = aim_ranges(entries, styles)
        except (OSError, ValueError, TypeError, AttributeError, yaml.YAMLError):
            ranges = {}
        if not any(ranges.values()):
            return (f'狙うための表 {path} がありません '
                    '(実機なら real_throw_sweep で測って make_throw_table で作る)')
        self.throw_entries = entries
        self.throw_ranges = ranges
        self.style_mode = mode
        self.style_order = tuple(styles)
        return None

    def robot_throw(self, balls, ball, jack, human_d):
        jack_xy = (jack.position.x, jack.position.y)
        mode = self.style_mode
        if mode == 'rotate':
            choice = None
            order = self.style_order
            for _ in order:
                skip = self.match.get('rotate_skip', 0)
                style = order[(self.match['robot_throws'] + skip) % len(order)]
                choice = self.pick_target(balls, jack_xy, (style,))
                if choice is not None:
                    styles = (style,)
                    break
                self.match['rotate_skip'] = skip + 1
                self.get_logger().info(f'{style} では狙える場所が無いので、次の投げ方にします')
        else:
            styles = tuple(self.throw_ranges)
            choice = self.pick_target(balls, jack_xy, styles)
        if choice is None:
            self.pause('ジャックのまわりに狙える場所がありません')
            return
        target, fallback, learned, learned_style = choice
        valid_styles = {
            style: (math.hypot(*target),) * 2 for style in styles
            if targeting.aim(self.throw_entries, *target, (style,)) is not None
        }

        def choose(aim, reachable):
            others = [(b.position.x, b.position.y) for b in balls if b is not ball and b is not jack]
            return choose_style(
                aim, jack_xy, others, reachable, self.court_rect,
                near_threshold=self.get_parameter('style_near_threshold').value,
                ball_diameter=ball.diameter or self.court['ball']['diameter'])

        if learned_style in valid_styles:
            style, reason = learned_style, '学習した作戦が選んだ投げ方'
        elif mode == 'auto':
            style, reason = choose(target, valid_styles)
            if style is None:
                preferred = self.get_parameter('throw_style').value
                style = preferred if preferred in valid_styles else next(iter(valid_styles))
                reason = '狙いに届く投げ方を選びました'
        else:
            style = styles[0]
            reason = '発表用: 投げ方を順番に使います' if mode == 'rotate' else '設定で投げ方を指定しました'
        if mode == 'auto' and self.get_parameter('ensure_all_styles').value:
            unused = [s for s in self.style_order
                      if self.throw_ranges.get(s) and s not in self.match['used_styles']]
            if unused and style not in unused:
                choices = {}
                for candidate in unused:
                    choice = self.pick_target(balls, jack_xy, (candidate,))
                    if choice is not None:
                        choices[candidate] = choice
                if choices:
                    style = next(iter(choices))
                    for candidate in ('sidearm', 'pendulum', 'overhand'):
                        if candidate not in choices:
                            continue
                        aim = choices[candidate][0]
                        selected, _ = choose(aim, {candidate: (math.hypot(*aim),) * 2})
                        if selected == candidate:
                            style = candidate
                            break
                    target, fallback, learned, _ = choices[style]
                    reason = 'まだ見せていない投げ方: ' + STYLE_DESCRIPTIONS[style]
        self.send_throw(balls, ball, jack_xy, human_d, target, fallback, learned, style, reason)

    def pick_target(self, balls, jack_xy, styles):
        ranges = sorted({bounds for style in styles for bounds in self.throw_ranges[style]})
        if not ranges:
            return None

        def can_aim(x, y):
            return targeting.aim(self.throw_entries, x, y, styles) is not None

        fallback = ''
        if self.strategy == 'learned':
            robot_xys = [(b.position.x, b.position.y) for b in balls if b.type == self.robot_type]
            human_xys = [(b.position.x, b.position.y) for b in balls if b.type == self.human_type]
            obs = build_observation(
                jack_xy, robot_xys, human_xys, self.robot_left, self.match['human_left'],
                self.match['first'] == ROBOT, court_rect=self.court_rect,
                balls_per_side=self.balls_per_team)
            action = act(self.strategy_policy, obs)
            # 新しい方策は (投げ方, 狙い) を返す. 古い方策 (狙いだけ) なら、投げ方は規則で選ぶ
            learned_style = action[0] if isinstance(action, tuple) and isinstance(action[0], str) else None
            learned_target = tuple(map(float, action_to_target(action, jack_xy)))
            if inside_rect(*learned_target, self.court_rect) and can_aim(*learned_target):
                return learned_target, '', True, learned_style
            fallback = '学習した作戦の狙いが届かないので、ルールの作戦: '

        standoff = self.get_parameter('jack_standoff').value
        clearance = self.get_parameter('game_clearance').value
        roll = self.get_parameter('throw_roll').value
        candidates = [
            choose_game_target(jack_xy, balls, standoff, clearance, self.court_rect, reach,
                               roll=roll, can_aim=can_aim)
            for reach in ranges
        ]
        target = min((p for p in candidates if p is not None),
                     key=lambda p: (round(math.dist(p, jack_xy), 12), math.hypot(*p)),
                     default=None)
        if target is not None:
            return target, fallback, False, None
        for reach in reversed(ranges):
            candidate = choose_game_target_always(
                jack_xy, balls, standoff, clearance, self.court_rect, reach, roll=roll, can_aim=can_aim)
            if candidate is not None:
                x, y, note = candidate
                return (x, y), fallback + note, False, None
        return None

    def send_throw(self, balls, ball, jack_xy, human_d, target, fallback, learned, style, reason):
        self.target = target
        target_distance = math.dist(target, jack_xy)
        prefix = '学習した作戦: ' if learned else fallback
        self.target_reason = f'{prefix}ジャックから {target_distance * 100:.1f} cm。'
        if not learned and math.isfinite(human_d):
            if target_distance < human_d:
                self.target_reason += f'人の一番近い球 ({human_d * 100:.1f} cm) より近くを狙います。'
            else:
                self.target_reason += f'人の一番近い球はジャックから {human_d * 100:.1f} cm。'
        point = PointStamped()
        point.header.stamp = self.get_clock().now().to_msg()
        point.header.frame_id = 'base_link'
        point.point.x, point.point.y = target
        self.target_pub.publish(point)
        self.throw_style, self.style_reason = style, reason
        goal = ThrowBall.Goal(aim=True, style=STYLES[style])
        goal.ball = ball
        goal.obstacles = [b for b in balls if b is not ball]
        goal.target.x, goal.target.y = target
        self.waiting_for = 'throw'
        self.say(f'ロボットの番です ({self.match["robot_throws"] + 1} 球目). '
                 f'({target[0]:.3f}, {target[1]:.3f}) を狙って投げます')
        try:
            future = self.throw_client.send_goal_async(goal)
        except Exception as exc:
            self.pause(f'ThrowBall の依頼を出せませんでした: {exc}')
            return
        self.goal_pending = True
        self.wait_for_arm(future, 'throw_goal_timeout', '投球の受付', self.on_goal_response,
                          on_late=self.cancel_late_goal)

    def cancel_late_goal(self, future):
        try:
            handle = future.result()
            if handle.accepted:
                handle.cancel_goal_async()
        except Exception as exc:
            self.get_logger().warning(f'遅れて返事が来た投球を止められませんでした: {exc}')

    def on_goal_response(self, future):
        self.goal_pending = False
        try:
            handle = future.result()
        except Exception as exc:
            self.throw_failed(f'ThrowBall の依頼の返事を受け取れませんでした: {exc}')
            return
        if not handle.accepted:
            self.throw_failed('ThrowBall の依頼が断られました')
            return
        self.throw_goal = handle
        if self.phase == 'stopping':
            self.cancel_throw()
        try:
            result = handle.get_result_async()
        except Exception as exc:
            self.cancel_throw()
            self.throw_goal = None
            self.pause(f'アームの状態が分からないため一時停止しました (投球の結果を待てません: {exc})')
            return
        self.wait_for_arm(result, 'throw_result_timeout', '投球の結果', self.on_throw_done)

    def on_throw_done(self, future):
        self.throw_goal = None
        if self.phase == 'stopping':
            self.finish_stop()
            return
        try:
            result = future.result().result
        except Exception as exc:
            self.pause(f'投球の結果を受け取れませんでした: {exc}')
            return
        if not result.success:
            # 指を開く前に失敗しても、後片付けでボールを落とすことがある. ボールがどこにあるかは人が見て、
            # 置き場にあれば「再開」、コートに行っていれば「投げたことにする」を選ぶ
            where = '指を開いた後' if result.released else '指を開く前'
            self.pause(f'投げられませんでした ({where}): {result.message}', can_count_throw=True)
            return
        self.match['used_styles'].add(self.throw_style)
        self.count_robot_throw()
        self.waiting_for = 'settle'
        self.publish_state()
        self.after(self.get_parameter('settle_time').value, self.look_then_step)

    def throw_failed(self, reason):
        if self.phase == 'stopping':
            self.finish_stop()
        else:
            self.pause(reason)

    def count_robot_throw(self):
        self.match['robot_throws'] += 1
        self.match['last'] = ROBOT

    def pause(self, reason, can_count_throw=False):
        self.phase = 'paused'
        self.waiting_for = None
        self.pause_reason = reason
        self.can_count_throw = can_count_throw
        self.say(reason)

    def finish(self, reason):
        balls = self.seen_balls()
        winner, points = match_result(balls, self.robot_type, self.human_type, self.court_rect)
        self.phase = 'finished'
        self.waiting_for = None
        text = f'試合終了 ({reason}). '
        text += f'{NAMES[winner]}の勝ち、{points} 点' if winner else '勝ち負けなし'
        self.say(text)


def main():
    rclpy.init()
    node = MatchNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
