"""【L0】シナリオファイルのボール位置を、そのまま検出結果として出すノード.

カメラも検出ノードも使わずに、boccia_game と boccia_manipulation の動作確認ができる.

出力: /boccia/balls (BallArray)
パラメータ:
  scenario:     シナリオファイル (config/scenario_default.yaml の形式) のパス
  court_config: court.yaml のパス (ボールの直径を読む)
  rate:         出力する周期 [Hz]
"""

from math import hypot, isfinite

import rclpy
import yaml
from boccia_interfaces.msg import Ball, BallArray
from geometry_msgs.msg import PointStamped
from rclpy.node import Node
from std_srvs.srv import Trigger

TYPE_BY_NAME = {'jack': Ball.TYPE_JACK, 'red': Ball.TYPE_RED, 'blue': Ball.TYPE_BLUE}


class PlacedBalls:
    """クリックで足した球だけを、番号とコート上の位置で持つ."""

    def __init__(self, first_id):
        self.next_id = first_id
        self.balls = {}

    def add(self, color, x, y):
        if not (isfinite(x) and isfinite(y)):
            return
        self.balls[self.next_id] = (color, x, y)
        self.next_id += 1

    def remove(self, x, y):
        if not self.balls or not (isfinite(x) and isfinite(y)):
            return

        def distance(ball_id):
            _, ball_x, ball_y = self.balls[ball_id]
            return hypot(ball_x - x, ball_y - y)

        nearest = min(self.balls, key=distance)
        if distance(nearest) <= 0.06:
            del self.balls[nearest]

    def clear(self):
        self.balls.clear()


def scenario_to_balls(scenario: dict, ball_diameter: float, jack_diameter: float) -> list[Ball]:
    """シナリオの balls を Ball のリストにする. id は書かれた順に 1 から振る."""
    balls = []
    for i, entry in enumerate(scenario['balls'], start=1):
        name = entry['type']
        if name not in TYPE_BY_NAME:
            raise ValueError(f'{i} 個目のボールの type "{name}" が不明です (jack / red / blue)')
        ball = Ball()
        ball.type = TYPE_BY_NAME[name]
        ball.id = i
        ball.position.x = float(entry['x'])
        ball.position.y = float(entry['y'])
        ball.position.z = float(entry['z'])
        ball.diameter = float(jack_diameter if name == 'jack' else ball_diameter)
        ball.confidence = 1.0
        balls.append(ball)
    return balls


class FakeBallPublisher(Node):

    def __init__(self):
        super().__init__('fake_ball_publisher')
        self.declare_parameter('scenario', '')
        self.declare_parameter('court_config', '')
        self.declare_parameter('rate', 5.0)

        scenario_path = self.get_parameter('scenario').value
        court_path = self.get_parameter('court_config').value
        if not scenario_path or not court_path:
            raise RuntimeError('scenario と court_config パラメータにファイルのパスを指定してください')
        with open(scenario_path) as f:
            scenario = yaml.safe_load(f)
        with open(court_path) as f:
            court = yaml.safe_load(f)

        self.frame_id = scenario['frame_id']
        self.ball_diameter = float(court['ball']['diameter'])
        self.ball_z = float(court['court']['surface_z']) + self.ball_diameter / 2
        self.balls = scenario_to_balls(
            scenario, self.ball_diameter, court['ball']['jack_diameter'])
        self.placed = PlacedBalls(len(self.balls) + 1)

        self.pub = self.create_publisher(BallArray, '/boccia/balls', 10)
        self.create_subscription(PointStamped, '/boccia/sim_place_ball',
                                 lambda msg: self.on_place(msg, 'blue'), 10)
        self.create_subscription(PointStamped, '/boccia/sim_place_robot_ball',
                                 lambda msg: self.on_place(msg, 'red'), 10)
        self.create_subscription(PointStamped, '/boccia/sim_remove_ball', self.on_remove, 10)
        self.create_service(Trigger, '/boccia/scene_reset', self.on_reset)
        self.create_timer(1.0 / self.get_parameter('rate').value, self.on_timer)
        self.get_logger().info(
            f'シナリオを読み込みました: {scenario_path} (ボール {len(self.balls)} 個)')

    def on_place(self, msg, color):
        if msg.header.frame_id == self.frame_id == 'base_link':
            self.placed.add(color, msg.point.x, msg.point.y)

    def on_remove(self, msg):
        if msg.header.frame_id == self.frame_id == 'base_link':
            self.placed.remove(msg.point.x, msg.point.y)

    def on_reset(self, _request, response):
        self.placed.clear()
        response.success = True
        response.message = '追加したボールを消しました'
        return response

    def on_timer(self):
        msg = BallArray()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = self.frame_id
        balls = self.balls.copy()
        for ball_id, (color, x, y) in self.placed.balls.items():
            ball = Ball()
            ball.id = ball_id
            ball.type = TYPE_BY_NAME[color]
            ball.position.x = x
            ball.position.y = y
            ball.position.z = self.ball_z
            ball.diameter = self.ball_diameter
            ball.confidence = 1.0
            balls.append(ball)
        msg.balls = balls
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = FakeBallPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
