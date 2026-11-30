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

GUI (match_gui) 用に、状態を /boccia/match_status (std_msgs/String)、
ロボットが狙う位置を /boccia/match_target (geometry_msgs/PointStamped) に出す.

ロボットの残りのボールの数は、ボール置き場 (supply_area) に見えている数で数える.
人の残りのボールの数は human_balls から、/boccia/human_done のたびに 1 個ずつ減らす.
"""

import rclpy
import yaml
from boccia_interfaces.action import ThrowBall
from boccia_interfaces.msg import Ball, BallArray
from geometry_msgs.msg import PointStamped
from rclpy.action import ActionClient
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import String
from std_srvs.srv import Trigger

from boccia_game.match import HUMAN, ROBOT, closest_distance, match_result, next_thrower
from boccia_game.selection import choose_game_target, find_jack, unplayed_balls

STYLES = {'auto': ThrowBall.Goal.STYLE_AUTO, 'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND}
NAMES = {ROBOT: 'ロボット', HUMAN: '人'}


class MatchNode(Node):

    def __init__(self):
        super().__init__('match')
        for name, default in [
            ('court_config', ''),
            ('human_balls', 3),          # 人が投げるボールの数
            ('robot_first', True),       # ロボットが先攻
            ('use_look', True),          # 手首のカメラ: 毎回 /boccia/look で見に行く
            ('throw_style', 'overhand'), # 実機では下投げで肘が過負荷になったので、上投げにしている
            ('settle_time', 3.0),        # 投げたあと、ボールが止まるまで待つ時間 [s]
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
        c, a = self.court['court'], self.court['supply_area']
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'],
                           c['origin']['y'], c['origin']['y'] + c['width'])
        self.supply_rect = (a['x_min'], a['x_max'], a['y_min'], a['y_max'])
        red = self.court['team_color'] == 'red'
        self.robot_type = Ball.TYPE_RED if red else Ball.TYPE_BLUE
        self.human_type = Ball.TYPE_BLUE if red else Ball.TYPE_RED

        self.balls = None          # 最後に見たボール (BallArray)
        self.match = None          # 試合中なら {'human_left', 'last', 'first', 'robot_throws'}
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
        self.target_pub = self.create_publisher(
            PointStamped, '/boccia/match_target', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.create_service(Trigger, '/boccia/start_match', self.on_start)
        self.create_service(Trigger, '/boccia/human_done', self.on_human_done)
        self.create_service(Trigger, '/boccia/stop_match', self.on_stop)
        self.say('試合の準備ができました (/boccia/start_match で始める)')

    def on_balls(self, msg: BallArray):
        self.balls = msg

    def say(self, text):
        self.get_logger().info(text)
        self.status_pub.publish(String(data=text))

    # ---- サービス ----

    def on_start(self, request, response):
        response.success = False
        if self.match is not None:
            response.message = '試合中です (/boccia/stop_match で止める)'
        elif not self.throw_client.server_is_ready():
            response.message = 'ThrowBall アクションサーバ (/boccia/throw_ball) が起動していません'
        elif self.use_look and not self.look_client.service_is_ready():
            response.message = '/boccia/look サービスが起動していません'
        else:
            first = ROBOT if self.get_parameter('robot_first').value else HUMAN
            self.match = {'human_left': self.get_parameter('human_balls').value, 'last': None,
                          'first': first, 'robot_throws': 0}
            response.success = True
            response.message = f'試合を始めます (先攻: {NAMES[first]})'
            self.say(response.message)
            self.look_then_step()
        return response

    def on_human_done(self, request, response):
        response.success = self.match is not None and self.waiting_for == HUMAN
        if not response.success:
            response.message = '今は人の番ではありません'
            return response
        self.match['human_left'] -= 1
        self.match['last'] = HUMAN
        response.message = f'受け付けました (人の残り {self.match["human_left"]} 個)'
        self.say(response.message)
        self.waiting_for = None
        self.look_then_step()
        return response

    def on_stop(self, request, response):
        response.success = self.match is not None
        response.message = '試合を止めました' if self.match else '試合中ではありません'
        if self.match is not None:
            self.match = None
            self.waiting_for = None
            self.say(response.message)
        return response

    # ---- 試合の進行 ----

    def after(self, delay, callback):
        """delay [s] 後に 1 回だけ callback を呼ぶ."""
        def fire():
            self.timer.cancel()
            self.destroy_timer(self.timer)
            self.timer = None
            callback()
        self.timer = self.create_timer(delay, fire)

    def look_then_step(self):
        """見に行ってから (手首のカメラのとき)、次に投げる側を決める."""
        if not self.use_look:
            self.step()
            return
        self.waiting_for = 'look'
        self.look_client.call_async(Trigger.Request()).add_done_callback(self.on_look_done)

    def on_look_done(self, future):
        if self.match is None:
            return
        result = future.result()
        if not result.success:
            self.finish(f'見に行くのに失敗しました: {result.message}')
            return
        self.after(0.3, self.step)   # 見た結果のトピックが届くのを少し待つ

    def step(self):
        """次に投げる側を決めて、ロボットなら投げる・人なら待つ. 両方投げ終わったら終わる."""
        if self.match is None:
            return
        self.waiting_for = None
        balls = list(self.balls.balls) if self.balls else []
        if find_jack(balls) is None:
            self.finish('ジャックボールが見つかりません')
            return
        robot_left = len(unplayed_balls(balls, self.robot_type, self.supply_rect,
                                        self.get_parameter('pick_max_reach').value))
        m = self.match
        who = next_thrower(balls, self.robot_type, self.human_type, self.court_rect,
                           robot_left, m['human_left'], m['first'], m['last'])
        robot_d = closest_distance(balls, self.robot_type, self.court_rect)
        human_d = closest_distance(balls, self.human_type, self.court_rect)
        self.get_logger().info(
            f'ジャックまでの一番近い距離: ロボット {robot_d * 100:.1f} cm、人 {human_d * 100:.1f} cm '
            f'(残り ロボット {robot_left}、人 {m["human_left"]})')
        if who is None:
            self.finish('両方とも投げ終わりました')
        elif who == HUMAN:
            self.waiting_for = HUMAN
            self.say(f'人の番です (残り {m["human_left"]} 個). 投げたら /boccia/human_done を呼んでください')
        else:
            self.robot_throw(balls)

    def robot_throw(self, balls):
        jack = find_jack(balls)
        target = choose_game_target(
            (jack.position.x, jack.position.y), balls, self.get_parameter('jack_standoff').value,
            self.get_parameter('game_clearance').value, self.court_rect,
            (self.get_parameter('throw_min_reach').value, self.get_parameter('throw_max_reach').value),
            roll=self.get_parameter('throw_roll').value)
        ball = unplayed_balls(balls, self.robot_type, self.supply_rect,
                              self.get_parameter('pick_max_reach').value)[0]
        if target is None:
            self.finish('ジャックのまわりに狙える場所がありません')
            return
        self.match['robot_throws'] += 1
        point = PointStamped()
        point.header.stamp = self.get_clock().now().to_msg()
        point.header.frame_id = 'base_link'
        point.point.x, point.point.y = target
        self.target_pub.publish(point)
        self.say(f'ロボットの番です ({self.match["robot_throws"]} 球目). '
                 f'({target[0]:.3f}, {target[1]:.3f}) を狙って投げます')
        goal = ThrowBall.Goal(aim=True, style=STYLES[self.get_parameter('throw_style').value])
        goal.ball = ball
        goal.obstacles = [b for b in balls if b is not ball]
        goal.target.x, goal.target.y = target
        self.waiting_for = 'throw'
        self.throw_client.send_goal_async(goal).add_done_callback(self.on_goal_response)

    def on_goal_response(self, future):
        handle = future.result()
        if not handle.accepted:
            self.finish('ThrowBall の依頼が断られました')
            return
        handle.get_result_async().add_done_callback(self.on_throw_done)

    def on_throw_done(self, future):
        if self.match is None:
            return
        result = future.result().result
        if not result.success:
            # 投げる前に失敗したなら、ボールは置き場に残っている. 続けると同じ失敗をくり返すので止める
            self.finish(f'投げられませんでした: {result.message}')
            return
        self.match['last'] = ROBOT
        self.waiting_for = 'settle'
        self.after(self.get_parameter('settle_time').value, self.look_then_step)

    def finish(self, reason):
        balls = list(self.balls.balls) if self.balls else []
        winner, points = match_result(balls, self.robot_type, self.human_type, self.court_rect)
        self.match = None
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
