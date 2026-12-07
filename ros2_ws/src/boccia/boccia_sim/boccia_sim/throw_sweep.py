"""Gazebo で投球を何回も試し、落ちた位置のばらつきを記録するスクリプト.

boccia_bringup の gazebo.launch.py を起動した状態で使う (MoveBall / ThrowBall サーバが必要).
毎回、ボール置き場 (court.yaml の supply) に赤ボールを 1 個置き直してから投げる.
コートにあった他のボールは最初に取り除く.

  ros2 run boccia_sim throw_sweep --speeds 1.0 1.5 --release-tilts 0.1 0.0 --repeats 3

記録 (CSV, 1 行 = 1 回):
  speed, release_tilt, lead, repeat      … 条件
  actual_release_tilt                    … 指が実際に開き始めた角度 (サーバが joint_states から測る)
  predicted_x, predicted_y               … 離した瞬間の位置・速度から計算した落下位置
  landing_x, landing_y                   … Gazebo でボールが最初に床に触れた位置
  final_x, final_y                       … 止まった位置
  style, direction                       … 投げ方 (overhand / underhand / roll / pendulum / sidearm)、向き [rad]
  apex_z, release_z                      … 床に触れるまでの最高点と、指が開いたときの高さ (どちらも床から [m])
  max_elbow_effort, max_shoulder_effort   … 振っている間の肘と肩の負担の最大値 [Nm]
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
from boccia_manipulation.move_ball_server import plan_pendulum, plan_sidearm
from boccia_manipulation.throw_math import ELBOW_JOINT, TILT_JOINT, plan_swing
from gz.msgs.pose_v_pb2 import Pose_V
from gz.transport import Node as GzNode
from rclpy.action import ActionClient
from rclpy.parameter import Parameter
from rclpy.parameter_client import AsyncParameterClient
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState

from boccia_sim.gazebo_ball_spawner import GazeboBallSpawner

BALL_NAME = 'boccia_ball_1_red'
FINGER_JOINT = 'crane_x7_gripper_finger_a_joint'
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


def find_landing(samples, release_time, contact_z):
    """指が開いてから、最初に床に触れた位置 (x, y)."""
    if release_time is not None:
        for stamp, x, y, z in samples:
            if stamp >= release_time and z <= contact_z:
                return x, y
    return math.nan, math.nan


def flight_measurements(samples, release_time, surface_z, contact_z):
    """指が開いたときの高さと、床に触れるまでの最高点を床から測る."""
    if release_time is None or not samples:
        return math.nan, math.nan
    release_z = min(samples, key=lambda sample: abs(sample[0] - release_time))[3] - surface_z
    apex_z = release_z
    for stamp, _, _, z in samples:
        if stamp < release_time:
            continue
        apex_z = max(apex_z, z - surface_z)
        if z <= contact_z:
            return apex_z, release_z
    return math.nan, release_z


def find_final_position(samples, ball_center_z, duration=0.2, tolerance=0.005):
    """最後の duration 秒間に、床の上でほとんど動いていなければ停止位置を返す."""
    if not samples:
        return math.nan, math.nan
    end, x, y, _ = samples[-1]
    start = end - duration
    for stamp, px, py, z in reversed(samples):
        if abs(z - ball_center_z) > tolerance or math.hypot(px - x, py - y) > tolerance:
            break
        if stamp <= start:
            return x, y
    return math.nan, math.nan


def mean_available(values):
    values = [value for value in values if math.isfinite(value)]
    return sum(values) / len(values) if values else math.nan


STYLES = {'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND, 'roll': ThrowBall.Goal.STYLE_ROLL,
          'pendulum': ThrowBall.Goal.STYLE_PENDULUM,
          'sidearm': ThrowBall.Goal.STYLE_SIDEARM}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--speeds', type=float, nargs='+', help='投げる速さ (転がしは m/s、振って投げるときは rad/s)')
    parser.add_argument('--release-tilts', type=float, nargs='+')
    parser.add_argument('--leads', type=float, nargs='+', default=[0.0])
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--direction-deg', type=float,
                        help='投げる向き [度] (サイドスローは既定 40、ほかは 0)')
    parser.add_argument('--style', choices=list(STYLES), default='overhand',
                        help='overhand: 上投げ / underhand: 下投げ / roll: 転がし / pendulum: 振り子投げ / sidearm: サイドスロー')
    parser.add_argument('--out', default='')
    parser.add_argument('--world', default='default')
    parser.add_argument('--base-z', type=float, default=1.015)
    parser.add_argument('--save-traj', action='store_true',
                        help='1 回ごとに、ボールの軌跡と関節角を <out>.traj<番号>.csv に保存する')
    args, ros_args = parser.parse_known_args()
    roll = args.style == 'roll'
    pendulum = args.style == 'pendulum'
    sidearm = args.style == 'sidearm'
    if args.direction_deg is None:
        args.direction_deg = 40.0 if sidearm else 0.0
    if args.speeds is None and sidearm:
        args.speeds = [2.0, 3.5, 4.3]
    if args.speeds is None:
        args.speeds = [2.0, 3.5, 4.3] if pendulum else [0.2, 0.3] if roll else [1.0, 1.5]
    if roll or sidearm:
        args.release_tilts = [0.0]
    elif args.release_tilts is None:
        args.release_tilts = [-1.25] if pendulum else [0.0]

    court_path = Path(get_package_share_directory('boccia_bringup')) / 'config' / 'court.yaml'
    court = yaml.safe_load(court_path.read_text())
    supply = court['supply']
    radius = court['ball']['diameter'] / 2
    surface_z = court['court']['surface_z']
    contact_z = surface_z + radius + 0.005
    out = Path(args.out or f'throw_sweep_{datetime.now():%Y%m%d_%H%M%S}.csv')

    rclpy.init(args=ros_args)
    node = rclpy.create_node('throw_sweep', parameter_overrides=[Parameter('use_sim_time', value=True)])
    client = ActionClient(node, ThrowBall, '/boccia/throw_ball')
    if not client.wait_for_server(timeout_sec=30.0):
        raise SystemExit('/boccia/throw_ball サーバが見つかりません (gazebo.launch.py を起動してください)')

    params = AsyncParameterClient(node, '/move_ball_server')
    if not params.wait_for_services(timeout_sec=5.0):
        raise SystemExit('投球サーバの設定を読めません')
    keys = ['swing_start_delay', 'swing_accel', 'gripper_holding']
    if roll:
        keys += ['roll_accel', 'roll_release_after']
    elif pendulum:
        keys += ['pendulum_ready_tilt', 'pendulum_takeback', 'pendulum_accel']
    elif sidearm:
        keys += ['sidearm_windup', 'sidearm_accel', 'sidearm_stop']
    settings = params.get_parameters(keys)
    rclpy.spin_until_future_complete(node, settings, timeout_sec=5.0)
    if not settings.done():
        raise SystemExit('投球サーバの設定を読むのに時間がかかりすぎました')
    values = [value.double_value for value in settings.result().values]
    swing_delay, swing_accel, holding = values[:3]
    if roll:
        roll_accel, roll_release_after = values[3:]
    # サーバが実際に指が開いた角度を測るときと同じしきい値を使う.
    open_threshold = holding + 0.05

    # ボール置き場に赤ボール 1 個だけを置くシナリオ (毎回これで置き直す)
    scenario = out.with_suffix('.scenario.yaml')
    scenario.write_text(yaml.safe_dump({'frame_id': 'base_link', 'balls': [
        {'type': 'red', 'x': supply['x'], 'y': supply['y'], 'z': radius}]}))
    spawner = GazeboBallSpawner(parameter_overrides=[
        Parameter('scenario', value=str(scenario)), Parameter('court_config', value=str(court_path)),
        Parameter('world', value=args.world), Parameter('base_z_in_gazebo', value=args.base_z),
        Parameter('remove_models', value=['wood_cube_5cm'] + OTHER_BALLS)])
    tracker = BallTracker(args.world, args.base_z)
    joints = []

    def on_joints(msg):
        pos = dict(zip(msg.name, msg.position))
        effort = dict(zip(msg.name, msg.effort))
        stamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        joints.append((time.monotonic(), stamp, pos.get(TILT_JOINT), pos.get(FINGER_JOINT),
                       effort.get(ELBOW_JOINT, math.nan), effort.get(TILT_JOINT, math.nan)))

    node.create_subscription(JointState, '/joint_states', on_joints, qos_profile_sensor_data)

    rows = []
    conditions = list(itertools.product(args.speeds, args.release_tilts, args.leads))
    total = len(conditions) * args.repeats
    with out.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['speed', 'release_tilt', 'lead', 'repeat', 'success', 'actual_release_tilt',
                         'predicted_x', 'predicted_y', 'landing_x', 'landing_y', 'final_x', 'final_y',
                         'style', 'direction', 'message', 'apex_z', 'release_z',
                         'max_elbow_effort', 'max_shoulder_effort'])
        n = 0
        for (speed, tilt, lead), repeat in itertools.product(conditions, range(args.repeats)):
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
            goal.swing_speed, goal.release_tilt, goal.release_lead = speed, tilt, lead
            goal.style = STYLES[args.style]
            swing_stage = None

            def on_feedback(msg):
                nonlocal swing_stage
                if msg.feedback.stage == 'swing':
                    swing_stage = (time.monotonic(), node.get_clock().now().nanoseconds * 1e-9)

            future = client.send_goal_async(goal, feedback_callback=on_feedback)
            rclpy.spin_until_future_complete(node, future)
            res_future = future.result().get_result_async()
            rclpy.spin_until_future_complete(node, res_future, timeout_sec=180.0)
            res = res_future.result().result if res_future.done() else None
            end = time.monotonic() + 2.0   # 転がって止まるのを待つ
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.05)
            samples = tracker.get()
            release_time = None
            max_elbow = max_shoulder = math.nan
            if swing_stage is not None and res and (res.success or getattr(res, 'released', False)):
                stage_time, stage_stamp = swing_stage
                release_time = next((t for t, _, _, finger, _, _ in joints
                                     if t >= stage_time and finger is not None
                                     and finger > open_threshold), None)
                # 「swing」の通知から軌道開始までの待ち時間を除き、軌道の長さだけ測る.
                if roll:
                    duration = 2 * speed / roll_accel + roll_release_after / speed
                elif pendulum:
                    duration = plan_pendulum(speed, tilt, *values[3:]).points[-1][0]
                elif sidearm:
                    pan_limit = math.radians(157)
                    duration = plan_sidearm(speed, goal.direction, *values[3:],
                                            -pan_limit, pan_limit, math.inf).points[-1][0]
                else:
                    plan = plan_swing(speed, tilt, swing_accel,
                                      margin_after=0.0 if args.style == 'underhand' else 0.15)
                    duration = plan.points[-1][0]
                start = stage_stamp + swing_delay
                finish = start + duration
                efforts = [(abs(elbow), abs(shoulder)) for _, stamp, _, _, elbow, shoulder in joints
                           if start <= stamp <= finish]
                max_elbow = max((elbow for elbow, _ in efforts if math.isfinite(elbow)),
                                default=math.nan)
                max_shoulder = max((shoulder for _, shoulder in efforts if math.isfinite(shoulder)),
                                   default=math.nan)
            apex_z, release_z = flight_measurements(samples, release_time, surface_z, contact_z)
            land = find_landing(samples, release_time, contact_z)
            final = find_final_position(samples, surface_z + radius)
            ok = bool(res and res.success)
            row = [speed, tilt, lead, repeat, ok,
                   res.actual_release_tilt if res else math.nan,
                   res.predicted_landing.x if res else math.nan,
                   res.predicted_landing.y if res else math.nan,
                   *land, *final, args.style, goal.direction, res.message if res else 'タイムアウト',
                   apex_z, release_z, max_elbow, max_shoulder]
            writer.writerow(row)
            f.flush()
            if args.save_traj:
                with out.with_suffix(f'.traj{n}.csv').open('w', newline='') as tf:
                    tw = csv.writer(tf)
                    tw.writerow(['source', 't', 'a', 'b', 'c'])   # ball: x y z / joint: tilt finger
                    tw.writerows(['ball', *smp] for smp in samples)
                    tw.writerows(['joint', t, tilt_, finger, ''] for t, _, tilt_, finger, _, _ in joints)
            rows.append(row)
            if roll:
                motion = f'速さ {speed} m/s lead {lead}: 停止 ({final[0]:.3f}, {final[1]:.3f})'
            else:
                motion = (f'速さ {speed} 離す角度 {tilt:+.2f} lead {lead}: 落下 ({land[0]:.3f}, {land[1]:.3f}) '
                          f'実際に開いた角度 {row[5]:+.3f}')
            print(f'[{n}/{total}] {motion} 予想 ({row[6]:.3f}, {row[7]:.3f})'
                  + ('' if ok else f'  失敗: {row[14]}'), flush=True)

    print(f'\n記録: {out}')
    position_label = '停止位置' if roll else '落下位置'
    x_col, y_col = (10, 11) if roll else (8, 9)
    print(f'条件ごとの{position_label} (成功した回のみ):')
    print(' 速さ  離す角度  lead | 回数 | 平均 x   平均 y  | ばらつき x  y [cm] | 予想とのずれ x  y [cm] | '
          '開いた角度の平均 | 最高点の平均 [m] | 肘の最大負担の平均 [Nm]')
    for speed, tilt, lead in conditions:
        successful = [r for r in rows if r[:3] == [speed, tilt, lead] and r[4]]
        sel = [r for r in successful if not math.isnan(r[x_col])]
        apex_mean = mean_available(r[15] for r in successful)
        elbow_mean = mean_available(r[17] for r in successful)
        if not sel:
            print(f' {speed:4.2f}  {tilt:+.2f}   {lead:4.2f} |  0   | {position_label}なし | '
                  f'{apex_mean:.3f} | {elbow_mean:.3f}')
            continue
        k = len(sel)
        mean = lambda i: sum(r[i] for r in sel) / k                     # noqa: E731
        std = lambda i: math.sqrt(sum((r[i] - mean(i)) ** 2 for r in sel) / k)  # noqa: E731
        print(f' {speed:4.2f}  {tilt:+.2f}   {lead:4.2f} | {k:3d}  | {mean(x_col):6.3f}  {mean(y_col):6.3f} | '
              f'{100 * std(x_col):6.1f} {100 * std(y_col):5.1f}       | {100 * (mean(x_col) - mean(6)):+6.1f} '
              f'{100 * (mean(y_col) - mean(7)):+5.1f}          | {mean(5):+.3f} | '
              f'{apex_mean:.3f} | {elbow_mean:.3f}')

    tracker.close()
    spawner.destroy_node()
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
