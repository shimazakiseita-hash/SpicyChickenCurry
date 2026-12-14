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
NAMES = {ROBOT: 'ロボット', HUMAN: '人'}


class MatchNode(Node):

    def __init__(self):
        super().__init__('match')
        policy_path = Path(get_package_share_directory('boccia_game')) / 'policies/strategy_v1.npz'
        for name, default in [
            ('court_config', ''),
            ('tie_tolerance', 0.015),    # 同じ距離として扱う差 [m]
            ('robot_first', True),       # ロボットが先攻
            ('use_look', True),          # 手首のカメラ: 毎回 /boccia/look で見に行く
            ('throw_style', 'overhand'), # 実機では下投げで肘が過負荷になったので、上投げにしている
            ('throw_styles', list(THROW_STYLES)),
            ('style_mode', 'auto'),   # auto (状況で選ぶ) / rotate (順番に使う、発表用) / overhand / pendulum / sidearm
            ('style_near_threshold', 0.95),
            ('throw_table', 'throw_table.yaml'),
            ('settle_time', 3.0),        # 投げたあと、ボールが止まるまで待つ時間 [s]
            ('strategy', 'rule'),
            ('strategy_policy', str(policy_path)),
            # 狙う位置の決め方 (game_manager と同じ意味)
            ('jack_standoff', 0.085), ('game_clearance', 0.085), ('throw_roll', 0.08),
            ('throw_min_reach', 0.22), ('throw_max_reach', 0.54), ('pick_max_reach', 0.50),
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

    def publish_state(self):
        balls = list(self.balls.balls) if self.balls and self.match is not None else []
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
            first = ROBOT if self.get_parameter('robot_first').value else HUMAN
            self.match = {'human_left': self.get_parameter('human_balls').value, 'last': None,
                          'first': first, 'robot_throws': 0,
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
            self.clear_timer()
            self.turn = None
            self.waiting_for = None
            self.pause_reason = None
            self.can_count_throw = False
            self.phase = 'stopping'
            if self.throw_goal is not None or self.goal_pending:
                self.waiting_for = 'throw'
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
        match_id = self.match_id
        try:
            future = self.look_client.call_async(Trigger.Request())
        except Exception as exc:
            self.pause(f'見に行くのに失敗しました: {exc}')
            return
        future.add_done_callback(lambda done: self.on_look_done(done, match_id))

    def on_look_done(self, future, match_id):
        if match_id != self.match_id or self.phase != 'running':
            return
        try:
            result = future.result()
        except Exception as exc:
            self.pause(f'見に行くのに失敗しました: {exc}')
            return
        if not result.success:
            self.pause(f'見に行くのに失敗しました: {result.message}')
            return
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
        balls = list(self.balls.balls) if self.balls else []
        jack = find_jack(balls)
        if jack is None:
            self.pause('ジャックボールが見つかりません')
            return
        if not inside_rect(jack.position.x, jack.position.y, self.court_rect):
            self.pause('ジャックがコートの外です。ジャックをコートの中央に戻して再開')
            return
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

    def robot_throw(self, balls, ball, jack, human_d):
        jack_xy = (jack.position.x, jack.position.y)
        mode = self.get_parameter('style_mode').value
        if mode == 'rotate':   # 発表用: 投げるたびに throw_styles を順番に使う. 狙いもその投げ方の届く範囲から選ぶ
            order = self.get_parameter('throw_styles').value
            skip = self.match.get('rotate_skip', 0)   # 狙えない投げ方を飛ばした数
            mode = order[(self.match['robot_throws'] + skip) % len(order)]
            rotate_reason = '発表用: 投げ方を順番に使います'
        else:
            rotate_reason = None
        styles = self.get_parameter('throw_styles').value if mode == 'auto' else [mode]
        if any(style not in THROW_STYLES for style in styles):
            self.pause('投げ方は overhand・pendulum・sidearm から指定してください')
            return
        config = Path(get_package_share_directory('boccia_manipulation')) / 'config'
        path = config / (self.get_parameter('throw_table').value or 'throw_table.yaml')
        try:
            entries = targeting.load_table(path)
        except FileNotFoundError:
            self.get_logger().warn(f'狙うための表 {path} がありません')
            entries = []
        reach_by_style = {style: targeting.reach_range(entries, (style,)) for style in styles}

        # 重なる範囲をまとめ、どの投げ方も届かない間は候補から外す.
        ranges = []
        for lo, hi in sorted(bounds for bounds in reach_by_style.values() if bounds is not None):
            if ranges and lo <= ranges[-1][1]:
                ranges[-1] = (ranges[-1][0], max(ranges[-1][1], hi))
            else:
                ranges.append((lo, hi))
        if not ranges:
            ranges.append((self.get_parameter('throw_min_reach').value,
                           self.get_parameter('throw_max_reach').value))
        target = None
        fallback = ''
        learned_style = None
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
            distance = math.hypot(*learned_target)
            # 届く範囲の端では、浮動小数点の丸めで少しずれることがある.
            if (inside_rect(*learned_target, self.court_rect)
                    and any(lo - 1e-12 <= distance <= hi + 1e-12 for lo, hi in ranges)):
                target = learned_target
            else:
                fallback = '学習した作戦の狙いが届かないので、ルールの作戦: '
                self.get_logger().warn(f'{fallback}狙いを選び直します')
        learned = target is not None
        if not learned:
            candidates = [
                choose_game_target(
                    jack_xy, balls, self.get_parameter('jack_standoff').value,
                    self.get_parameter('game_clearance').value, self.court_rect, reach,
                    roll=self.get_parameter('throw_roll').value)
                for reach in ranges
            ]
            target = min((p for p in candidates if p is not None),
                         key=lambda p: (round(math.dist(p, jack_xy), 12), math.hypot(*p)),
                         default=None)
            if target is None:
                # 混んでいて見つからなくても、本物のボッチャのように必ず投げる (条件を少しずつゆるめる)
                x, y, note = choose_game_target_always(
                    jack_xy, balls, self.get_parameter('jack_standoff').value,
                    self.get_parameter('game_clearance').value, self.court_rect, ranges[-1],
                    roll=self.get_parameter('throw_roll').value)
                target, fallback = (x, y), fallback + note
        if target is None:
            if rotate_reason and self.match.get('rotate_skip', 0) < len(self.get_parameter('throw_styles').value) - 1:
                # 発表用の順番で、この投げ方では狙える場所が無い → 次の投げ方にする
                self.match['rotate_skip'] = self.match.get('rotate_skip', 0) + 1
                self.get_logger().info(f'{mode} では狙える場所が無いので、次の投げ方にします')
                self.robot_throw(balls, ball, jack, human_d)
                return
            self.pause('ジャックのまわりに狙える場所がありません')
            return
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
        style_range = reach_by_style.get(learned_style) if learned and learned_style else None
        if (learned and style_range is not None
                and style_range[0] - 1e-9 <= math.hypot(*target) <= style_range[1] + 1e-9):
            style, reason = learned_style, '学習した作戦が選んだ投げ方'
        elif mode == 'auto':
            others = [(b.position.x, b.position.y) for b in balls if b is not ball and b is not jack]
            style, reason = choose_style(
                target, jack_xy, others, reach_by_style, self.court_rect,
                near_threshold=self.get_parameter('style_near_threshold').value,
                ball_diameter=ball.diameter or self.court['ball']['diameter'])
        else:
            style, reason = mode, rotate_reason or '設定で投げ方を指定しました'
            if reach_by_style[mode] is None:
                style, reason = None, '指定した投げ方の記録がありません'
        if style is None:
            style = self.get_parameter('throw_style').value
            reason += '。設定済みの投げ方に戻します'
            self.get_logger().warn(reason)
        self.throw_style, self.style_reason = style, reason
        goal = ThrowBall.Goal(aim=True, style=STYLES[style])
        goal.ball = ball
        goal.obstacles = [b for b in balls if b is not ball]
        goal.target.x, goal.target.y = target
        self.waiting_for = 'throw'
        self.say(f'ロボットの番です ({self.match["robot_throws"] + 1} 球目). '
                 f'({target[0]:.3f}, {target[1]:.3f}) を狙って投げます')
        match_id = self.match_id
        try:
            future = self.throw_client.send_goal_async(goal)
        except Exception as exc:
            self.pause(f'ThrowBall の依頼を出せませんでした: {exc}')
            return
        self.goal_pending = True
        future.add_done_callback(lambda done: self.on_goal_response(done, match_id))

    def on_goal_response(self, future, match_id):
        if match_id != self.match_id or self.phase not in ('running', 'stopping'):
            return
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
        handle.get_result_async().add_done_callback(lambda done: self.on_throw_done(done, match_id))
        if self.phase == 'stopping':
            self.cancel_throw()

    def on_throw_done(self, future, match_id):
        if match_id != self.match_id or self.phase not in ('running', 'stopping'):
            return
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
        balls = list(self.balls.balls) if self.balls else []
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
