"""Gazebo で投球を何回も試し、落ちた位置のばらつきを記録するスクリプト.

boccia_bringup の gazebo.launch.py を起動した状態で使う (MoveBall / ThrowBall サーバが必要).
毎回、ボール置き場 (court.yaml の supply) に赤ボールを 1 個置き直してから投げる.
コートにあった他のボールは最初に取り除く.

  ros2 run boccia_sim throw_sweep --speeds 0.5 0.7 1.0 --release-positions 0.30 0.35 0.40 --repeats 3

記録 (CSV, 1 行 = 1 回):
  speed, release_position, repeat          … 手先速度 [m/s]、離す位置 [m]、試行番号
  actual_release_position                 … 実際にボールを離した手先位置 [m]
  predicted_x, predicted_y               … サーバが予測した停止位置 [m]
  landing_x, landing_y                   … 最初に床へ接触した位置 [m]
  final_x, final_y                       … 計測終了時の位置 [m]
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
    """Gazebo のトピックから、投げるボールの位置を記録する."""

    def __init__(self, world, base_z):
        self.base_z = base_z
        self.lock = threading.Lock()
        self.samples = []
        self.topic = f'/world/{world}/pose/info'
        self.node = GzNode()
        self.node.subscribe(Pose_V, self.topic, self.on_poses)

    def on_poses(self, msg):
        for pose in msg.pose:
            if pose.name == BALL_NAME:
                with self.lock:
                    self.samples.append((
                        time.monotonic(),
                        pose.position.x,
                        pose.position.y,
                        pose.position.z - self.base_z
                    ))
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
    """一度 high より高く上がったあと、最初に台に触れた位置を返す."""
    lifted = False

    for _, x, y, z in samples:
        if z > high:
            lifted = True
        elif lifted and z <= radius + touch:
            return x, y

    return math.nan, math.nan


def main():
    parser = argparse.ArgumentParser(
        description=__doc__.split('\n')[0]
    )

    # 投球条件
    parser.add_argument(
        '--speeds',
        type=float,
        nargs='+',
        default=[1.0, 1.5],
        help='手先の投球速度 [m/s] (複数指定可)'
    )

    parser.add_argument(
        '--release-positions', '--release-position',
        dest='release_positions',
        type=float,
        nargs='+',
        default=[0.30, 0.35, 0.40],
        help='ボールを離す手先位置 [m] (複数指定可)'
    )

    parser.add_argument(
        '--repeats',
        type=int,
        default=3
    )

    parser.add_argument(
        '--direction-deg',
        type=float,
        default=0.0
    )

    parser.add_argument(
        '--style',
        choices=['overhand', 'underhand'],
        default='underhand'
    )

    parser.add_argument('--out', default='')
    parser.add_argument('--world', default='default')
    parser.add_argument('--base-z', type=float, default=1.015)

    parser.add_argument(
        '--save-traj',
        action='store_true',
        help='1回ごとにボールの軌跡と関節角を保存する'
    )

    args, ros_args = parser.parse_known_args()

    if args.repeats < 1:
        parser.error('--repeats は 1 以上を指定してください')
    if any(not math.isfinite(v) or v <= 0.0 for v in args.speeds):
        parser.error('--speeds は 0 より大きい有限値 [m/s] を指定してください')
    if any(not math.isfinite(v) or v <= 0.0 for v in args.release_positions):
        parser.error('--release-positions は 0 より大きい有限値 [m] を指定してください')

    # コート設定
    court_path = (
        Path(get_package_share_directory('boccia_bringup'))
        / 'config'
        / 'court.yaml'
    )

    court = yaml.safe_load(court_path.read_text())

    supply = court['supply']
    radius = court['ball']['diameter'] / 2

    out = Path(
        args.out or
        f'throw_sweep_{datetime.now():%Y%m%d_%H%M%S}.csv'
    )

    out.parent.mkdir(parents=True, exist_ok=True)

    # ROS2初期化
    rclpy.init(args=ros_args)
    node = rclpy.create_node('throw_sweep')

    client = ActionClient(
        node,
        ThrowBall,
        '/boccia/throw_ball'
    )

    if not client.wait_for_server(timeout_sec=30.0):
        raise SystemExit(
            '/boccia/throw_ball サーバが見つかりません'
        )

    # ボール配置
    scenario = out.with_suffix('.scenario.yaml')

    scenario.write_text(
        yaml.safe_dump({
            'frame_id': 'base_link',
            'balls': [{
                'type': 'red',
                'x': supply['x'],
                'y': supply['y'],
                'z': radius
            }]
        })
    )

    spawner = GazeboBallSpawner(
        parameter_overrides=[
            Parameter('scenario', value=str(scenario)),
            Parameter('court_config', value=str(court_path)),
            Parameter('world', value=args.world),
            Parameter('base_z_in_gazebo', value=args.base_z),
            Parameter(
                'remove_models',
                value=['wood_cube_5cm'] + OTHER_BALLS
            )
        ]
    )

    tracker = BallTracker(args.world, args.base_z)

    joints = []

    if args.save_traj:

        def on_joints(msg):
            pos = dict(zip(msg.name, msg.position))

            joints.append((
                time.monotonic(),
                pos.get('crane_x7_shoulder_revolute_part_tilt_joint'),
                pos.get('crane_x7_upper_arm_revolute_part_rotate_joint'),
                pos.get('crane_x7_lower_arm_revolute_part_joint'),
                pos.get('crane_x7_gripper_finger_a_joint')
            ))

        node.create_subscription(
            JointState,
            '/joint_states',
            on_joints,
            100
        )

    # 速度と離す位置の組み合わせ
    conditions = list(itertools.product(
        args.speeds,
        args.release_positions
    ))

    total = len(conditions) * args.repeats

    rows = []

    with out.open('w', newline='') as f:

        writer = csv.writer(f)

        writer.writerow([
            'speed',
            'release_position',
            'repeat',
            'success',
            'actual_release_position',
            'predicted_x',
            'predicted_y',
            'landing_x',
            'landing_y',
            'final_x',
            'final_y',
            'style',
            'direction',
            'message'
        ])

        n = 0

        for (speed, release_position), repeat in itertools.product(
            conditions,
            range(args.repeats)
        ):

            n += 1

            # ボールを置き直す
            spawner.run()
            time.sleep(1.0)

            tracker.clear()
            joints.clear()

            # 投球Goal
            goal = ThrowBall.Goal()

            goal.ball = Ball(
                type=Ball.TYPE_RED,
                diameter=2 * radius,
                confidence=1.0
            )

            goal.ball.position.x = supply['x']
            goal.ball.position.y = supply['y']
            goal.ball.position.z = radius

            goal.direction = math.radians(args.direction_deg)

            goal.swing_speed = speed
            goal.release_position = release_position

            goal.style = (
                ThrowBall.Goal.STYLE_UNDERHAND
                if args.style == 'underhand'
                else ThrowBall.Goal.STYLE_OVERHAND
            )

            # Action送信
            future = client.send_goal_async(goal)

            print(
                f'[{n}/{total}] '
                f'速度={speed:.3f}, '
                f'離す位置={release_position:.3f}',
                flush=True
            )

            rclpy.spin_until_future_complete(node, future)

            goal_handle = future.result()

            if not goal_handle.accepted:
                res = None
            else:
                res_future = goal_handle.get_result_async()

                rclpy.spin_until_future_complete(
                    node,
                    res_future,
                    timeout_sec=180.0
                )

                res = (
                    res_future.result().result
                    if res_future.done()
                    else None
                )

            # ボールが停止するまで待つ
            end = time.monotonic() + 2.0

            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.05)

            samples = tracker.get()

            land = find_landing(samples, radius)

            final = (
                samples[-1][1:3]
                if samples
                else (math.nan, math.nan)
            )

            ok = bool(res and res.success)

            actual_release = (
                res.actual_release_position
                if res
                else math.nan
            )

            predicted_x = (
                res.predicted_landing.x
                if res
                else math.nan
            )

            predicted_y = (
                res.predicted_landing.y
                if res
                else math.nan
            )

            message = (
                res.message
                if res
                else 'タイムアウトまたはGoal拒否'
            )

            row = [
                speed,
                release_position,
                repeat + 1,
                ok,
                actual_release,
                predicted_x,
                predicted_y,
                *land,
                *final,
                args.style,
                goal.direction,
                message
            ]

            writer.writerow(row)
            f.flush()

            if args.save_traj:

                with out.with_suffix(
                    f'.traj{n}.csv'
                ).open('w', newline='') as tf:

                    tw = csv.writer(tf)

                    tw.writerow([
                        'source',
                        't',
                        'value1',
                        'value2',
                        'value3',
                        'value4'
                    ])

                    tw.writerows(
                        ['ball', *smp]
                        for smp in samples
                    )

                    tw.writerows(
                        ['joint', t, tilt, elbow, wrist, finger]
                        for t, tilt, elbow, wrist, finger in joints
                    )

            rows.append(row)

            print(
                f'[{n}/{total}] '
                f'初回接地=({land[0]:.3f}, {land[1]:.3f}) '
                f'予想=({predicted_x:.3f}, {predicted_y:.3f}) '
                f'実際の離す位置={actual_release:.3f}'
                + ('' if ok else f' 失敗: {message}'),
                flush=True
            )

    # 集計
    print(f'\n記録: {out}')

    print('\n条件ごとの停止位置（成功した回のみ）')

    print(
        '速度  離す位置 | 回数 | '
        '停止位置平均x  平均y | '
        '標準偏差x[cm]  標準偏差y[cm] | '
        '予測との差x[cm]  差y[cm]'
    )

    for speed, release_position in conditions:

        sel = [
            r for r in rows
            if r[0] == speed
            and r[1] == release_position
            and r[3]
            and not math.isnan(r[9])
        ]

        if not sel:
            print(
                f'{speed:.2f} {release_position:.3f} '
                '| 成功なし'
            )
            continue

        k = len(sel)

        def mean(i):
            return sum(r[i] for r in sel) / k

        def std(i):
            return math.sqrt(
                sum((r[i] - mean(i)) ** 2 for r in sel) / k
            )

        print(
            f'{speed:5.2f} {release_position:7.3f} | '
            f'{k:3d} | '
            f'{mean(9):6.3f} {mean(10):6.3f} | '
            f'{100 * std(9):6.1f} {100 * std(10):6.1f} | '
            f'{100 * (mean(9) - mean(5)):+6.1f} '
            f'{100 * (mean(10) - mean(6)):+6.1f}'
        )

    tracker.close()
    spawner.destroy_node()
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()