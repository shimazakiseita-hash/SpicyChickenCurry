"""Gazebo で、人の代わりにボールを置くノード (ロボット vs 人の試合を Gazebo で試すため).

/boccia/sim_place_ball (geometry_msgs/PointStamped, base_link) を受け取ると、その位置の少し上から
人のチームのボール (court.yaml の team_color と反対の色) を落とす. match_gui のコートの図を
クリックすると、このトピックが出る (use_look:=false のとき).

ボールの名前は boccia_ball_<11 から順に>_<色> (gazebo_ball_publisher が読む名前の決まり).
"""

import rclpy
import yaml
from geometry_msgs.msg import PointStamped

from boccia_sim.gazebo_ball_spawner import GazeboBallSpawner


class GazeboHumanThrower(GazeboBallSpawner):

    def __init__(self):
        super().__init__('gazebo_human_thrower')
        self.declare_parameter('drop_height', 0.03)   # ボールの下が台からこの高さになるように置いて落とす [m]
        with open(self.get_parameter('court_config').value) as f:
            self.court = yaml.safe_load(f)
        self.kind = 'blue' if self.court['team_color'] == 'red' else 'red'
        self.count = 10
        self.create_subscription(PointStamped, '/boccia/sim_place_ball', self.on_point, 10)
        self.get_logger().info(f'人の代わりに {self.kind} のボールを置きます (/boccia/sim_place_ball)')

    def on_point(self, msg: PointStamped):
        self.count += 1
        name = f'boccia_ball_{self.count}_{self.kind}'
        r = self.court['ball']['diameter'] / 2
        ok = self.place(name, self.kind, msg.point.x, msg.point.y, r + self.get_parameter('drop_height').value,
                        self.court)
        self.get_logger().info(f'{name} を ({msg.point.x:.3f}, {msg.point.y:.3f}) に置きました' if ok
                               else f'{name} を置けませんでした')


def main():
    rclpy.init()
    node = GazeboHumanThrower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
