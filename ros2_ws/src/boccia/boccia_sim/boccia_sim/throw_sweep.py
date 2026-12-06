"""Gazebo で投球を何回も試し、落ちた位置のばらつきを記録するスクリプト.

boccia_bringup の gazebo.launch.py を起動した状態で使う (MoveBall / ThrowBall サーバが必要).
毎回、ボール置き場 (court.yaml の supply) に赤ボールを 1 個置き直してから投げる.
コートにあった他のボールは最初に取り除く.

  ros2 run boccia_sim throw_sweep --speeds 1.0 1.5 --release-eblow 0.1 0.0 --repeats 3

記録 (CSV, 1 行 = 1 回):
  speed, release_eblow, lead, repeat      … 条件
  actual_release_ebliw                    … 指が実際に開き始めた角度 (サーバが joint_states から測る)
  predicted_x, predicted_y               … 離した瞬間の位置・速度から計算した落下位置
  landing_x, landing_y                   … Gazebo でボールが最初に台に触れた位置
  final_x, final_y                       … 止まった位置
  style, direction                       … 投げ方 (overhand / underhand)、向き [rad]
狙って投げるための表 (throw_table.yaml) は、この CSV から make_throw_table で作る.
最後に、条件ごとに落下位置の平均・ばらつき (標準偏差)・予想とのずれを表示する.
"""

import argparse
import csv
import itertools
import math
import threading
import time
from datetime import datetime
from pathlib import Path

import rclpy
import yaml
from ament_index_python.packages import get_package_share_directory
from boccia_interfaces.action import ThrowBall
from boccia_interfaces.msg import Ball
from gz.msgs.pose_v_pb2 import Pose_V
from gz.transport import Node as GzNode
from rclpy.action import ActionClient
from rclpy.parameter import Parameter
from sensor_msgs.msg import JointState

from boccia_sim.gazebo_ball_spawner import GazeboBallSpawner

BALL_NAME = 'boccia_ball_1_red'
# 置き直すボール以外の、gazebo_ball_spawner が置いたかもしれないボール (最初に全部取り除く)
OTHER_BALLS = [f'boccia_ball_{i}_{kind}' for i in range(1, 9) for kind in ('jack', 'red', 'blue')
               if f'boccia_ball_{i}_{kind}' != BALL_NAME]


class BallTracker:
    """Gazebo のトピックから、投げるボールの位置を記録する (gz-transport のスレッドで呼ばれる)."""

    def __init__(self, world, base_z):
        self.base_z = base_z
        self.lock = threading.Lock()
        self.samples = []   # (受け取った時刻 [s], x, y, z)  z は base_link 基準
        self.topic = f'/world/{world}/pose/info'
        self.node = GzNode()
        self.node.subscribe(Pose_V, self.topic, self.on_poses)

    def on_poses(self, msg):
        for pose in msg.pose:
            if pose.name == BALL_NAME:
                with self.lock:
                    self.samples.append((time.monotonic(), pose.position.x, pose.position.y,
                                         pose.position.z - self.base_z))
                return

    def clear(self):
        with self.lock:
            self.samples = []

    def get(self):
        with self.lock:
            return list(self.samples)

    def close(self):
        self.node.unsubscribe(self.topic)


def find_landing(samples, radius, high=0.15, touch=0.005):
    """一度 high より高く上がった (手に持って振った) あと、最初に台に触れた位置 (x, y)."""
    lifted = False
    for _, x, y, z in samples:
        if z > high:
            lifted = True
        elif lifted and z <= radius + touch:
            return x, y
    return math.nan, math.nan


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--speeds', type=float, nargs='+', default=[1.0, 1.5])
    parser.add_argument('--release-eblow', type=float, nargs='+', default=[0.0])
    parser.add_argument('--leads', type=float, nargs='+', default=[0.0])
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--direction-deg', type=float, default=0.0)
    parser.add_argument('--style', choices=['overhand', 'underhand'], default='underhand',
                        help='overhand: 上投げ / underhand: 下投げ')
    parser.add_argument('--out', default='')
    parser.add_argument('--world', default='default')
    parser.add_argument('--base-z', type=float, default=1.015)
    parser.add_argument('--save-traj', action='store_true',
                        help='1 回ごとに、ボールの軌跡と関節角を <out>.traj<番号>.csv に保存する')
    args, ros_args = parser.parse_known_args()

    court_path = Path(get_package_share_directory('boccia_bringup')) / 'config' / 'court.yaml'
    court = yaml.safe_load(court_path.read_text())
    supply = court['supply']
    radius = court['ball']['diameter'] / 2
    out = Path(args.out or f'throw_sweep_{datetime.now():%Y%m%d_%H%M%S}.csv')

    rclpy.init(args=ros_args)
    node = rclpy.create_node('throw_sweep')
    client = ActionClient(node, ThrowBall, '/boccia/throw_ball')
    if not client.wait_for_server(timeout_sec=30.0):
        raise SystemExit('/boccia/throw_ball サーバが見つかりません (gazebo.launch.py を起動してください)')

    # ボール置き場に赤ボール 1 個だけを置くシナリオ (毎回これで置き直す)
    scenario = out.with_suffix('.scenario.yaml')
    scenario.write_text(yaml.safe_dump({'frame_id': 'base_link', 'balls': [
        {'type': 'red', 'x': supply['x'], 'y': supply['y'], 'z': radius}]}))
    spawner = GazeboBallSpawner(parameter_overrides=[
        Parameter('scenario', value=str(scenario)), Parameter('court_config', value=str(court_path)),
        Parameter('world', value=args.world), Parameter('base_z_in_gazebo', value=args.base_z),
        Parameter('remove_models', value=['wood_cube_5cm'] + OTHER_BALLS)])
    tracker = BallTracker(args.world, args.base_z)
    joints = []   # (受け取った時刻 [s], eblow, finger)  --save-traj のときだけ使う
    if args.save_traj:
        def on_joints(msg):
            pos = dict(zip(msg.name, msg.position))
            joints.append((time.monotonic(), pos.get('crane_x7_shoulder_revolute_part_eblow_joint'),
                           pos.get('crane_x7_gripper_finger_a_joint')))
        node.create_subscription(JointState, '/joint_states', on_joints, 100)

    rows = []
    conditions = list(itertools.product(args.speeds, args.release_eblow, args.leads))
    total = len(conditions) * args.repeats
    with out.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['speed', 'release_eblow', 'lead', 'repeat', 'success', 'actual_release_eblow',
                         'predicted_x', 'predicted_y', 'landing_x', 'landing_y', 'final_x', 'final_y',
                         'style', 'direction', 'message'])
        n = 0
        for (speed, eblow, lead), repeat in itertools.product(conditions, range(args.repeats)):
            n += 1
            spawner.run()
            time.sleep(1.0)
            tracker.clear()
            joints.clear()
            goal = ThrowBall.Goal()
            goal.ball = Ball(type=Ball.TYPE_RED, diameter=2 * radius, confidence=1.0)
            goal.ball.position.x, goal.ball.position.y, goal.ball.position.z = (
                supply['x'], supply['y'], radius)
            goal.direction = math.radians(args.direction_deg)
            goal.swing_speed, goal.release_eblow, goal.release_lead = speed, eblow, lead
            goal.style = (ThrowBall.Goal.STYLE_UNDERHAND if args.style == 'underhand'
                          else ThrowBall.Goal.STYLE_OVERHAND)
            future = client.send_goal_async(goal)
            print(
    f'[DEBUG] 送信するボール座標: '
    f'x={goal.ball.position.x:.4f}, '
    f'y={goal.ball.position.y:.4f}, '
    f'z={goal.ball.position.z:.4f}',
    flush=True
            )
            rclpy.spin_until_future_complete(node, future)
            res_future = future.result().get_result_async()
            rclpy.spin_until_future_complete(node, res_future, timeout_sec=180.0)
            res = res_future.result().result if res_future.done() else None
            end = time.monotonic() + 2.0   # 転がって止まるのを待つ
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.05)
            samples = tracker.get()
            land = find_landing(samples, radius)
            final = samples[-1][1:3] if samples else (math.nan, math.nan)
            ok = bool(res and res.success)
            row = [speed, eblow, lead, repeat, ok,
                   res.actual_release_eblow if res else math.nan,
                   res.predicted_landing.x if res else math.nan,
                   res.predicted_landing.y if res else math.nan,
                   *land, *final, args.style, goal.direction, res.message if res else 'タイムアウト']
            writer.writerow(row)
            f.flush()
            if args.save_traj:
                with out.with_suffix(f'.traj{n}.csv').open('w', newline='') as tf:
                    tw = csv.writer(tf)
                    tw.writerow(['source', 't', 'a', 'b', 'c'])   # ball: x y z / joint: eblow finger
                    tw.writerows(['ball', *smp] for smp in samples)
                    tw.writerows(['joint', t, eblow_, finger, ''] for t, eblow_, finger in joints)
            rows.append(row)
            print(f'[{n}/{total}] 速さ {speed} 離す角度 {eblow:+.2f} lead {lead}: '
                  f'落下 ({land[0]:.3f}, {land[1]:.3f}) 予想 ({row[6]:.3f}, {row[7]:.3f}) '
                  f'実際に開いた角度 {row[5]:+.3f}' + ('' if ok else f'  失敗: {row[-1]}'),
                  flush=True)

    print(f'\n記録: {out}')
    print('条件ごとの落下位置 (成功した回のみ):')
    print(' 速さ  離す角度  lead | 回数 | 平均 x   平均 y  | ばらつき x  y [cm] | 予想とのずれ x  y [cm] | 開いた角度の平均')
    for speed, eblow, lead in conditions:
        sel = [r for r in rows if r[0] == speed and r[1] == eblow and r[2] == lead and r[4]
               and not math.isnan(r[8])]
        if not sel:
            print(f' {speed:4.2f}  {eblow:+.2f}   {lead:4.2f} |  0   | (成功なし)')
            continue
        k = len(sel)
        mean = lambda i: sum(r[i] for r in sel) / k                     # noqa: E731
        std = lambda i: math.sqrt(sum((r[i] - mean(i)) ** 2 for r in sel) / k)  # noqa: E731
        print(f' {speed:4.2f}  {eblow:+.2f}   {lead:4.2f} | {k:3d}  | {mean(8):6.3f}  {mean(9):6.3f} | '
              f'{100 * std(8):6.1f} {100 * std(9):5.1f}       | {100 * (mean(8) - mean(6)):+6.1f} '
              f'{100 * (mean(9) - mean(7)):+5.1f}          | {mean(5):+.3f}')

    tracker.close()
    spawner.destroy_node()
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
