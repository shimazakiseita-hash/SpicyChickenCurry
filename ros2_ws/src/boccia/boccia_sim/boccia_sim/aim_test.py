"""Gazebo で「狙って投げる」(ThrowBall の aim: true) を試し、目標からのずれを測るスクリプト.

boccia_bringup の gazebo.launch.py を起動した状態で使う. 投げ方はサーバが表 (throw_table.yaml) から決める.
毎回ボール置き場に赤ボールを 1 個置き直してから投げる (throw_sweep と同じ).

  ros2 run boccia_sim aim_test --targets 0.25,0.0 0.35,0.10 0.40,-0.10 --repeats 2
  ros2 run boccia_sim aim_test --targets 0.35,0.0 --style underhand

記録 (CSV, 1 行 = 1 回): 目標、サーバが選んだ投げ方、最初に落ちた位置、止まった位置、目標からのずれ.
表 (throw_table.yaml) を止まった位置で作ったときは、止まった位置のずれ (error) を見る.
"""

import argparse
import csv
import itertools
import math
import time
from datetime import datetime
from pathlib import Path

import rclpy
import yaml
from ament_index_python.packages import get_package_share_directory
from boccia_interfaces.action import ThrowBall
from boccia_interfaces.msg import Ball
from rclpy.action import ActionClient
from rclpy.parameter import Parameter

from boccia_sim.gazebo_ball_spawner import GazeboBallSpawner
from boccia_sim.throw_sweep import OTHER_BALLS, BallTracker, find_landing

STYLES = {'auto': ThrowBall.Goal.STYLE_AUTO, 'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND}
STYLE_NAMES = {ThrowBall.Goal.STYLE_OVERHAND: '上投げ', ThrowBall.Goal.STYLE_UNDERHAND: '下投げ'}


def parse_xy(text):
    x, y = text.split(',')
    return float(x), float(y)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--targets', type=parse_xy, nargs='+', required=True, help='狙う位置 x,y [m] (base_link)')
    parser.add_argument('--repeats', type=int, default=1)
    parser.add_argument('--style', choices=list(STYLES), default='auto')
    parser.add_argument('--out', default='')
    parser.add_argument('--world', default='default')
    parser.add_argument('--base-z', type=float, default=1.015)
    args, ros_args = parser.parse_known_args()

    court_path = Path(get_package_share_directory('boccia_bringup')) / 'config' / 'court.yaml'
    court = yaml.safe_load(court_path.read_text())
    supply = court['supply']
    radius = court['ball']['diameter'] / 2
    out = Path(args.out or f'aim_test_{datetime.now():%Y%m%d_%H%M%S}.csv')

    rclpy.init(args=ros_args)
    node = rclpy.create_node('aim_test')
    client = ActionClient(node, ThrowBall, '/boccia/throw_ball')
    if not client.wait_for_server(timeout_sec=30.0):
        raise SystemExit('/boccia/throw_ball サーバが見つかりません (gazebo.launch.py を起動してください)')
    scenario = out.with_suffix('.scenario.yaml')
    scenario.write_text(yaml.safe_dump({'frame_id': 'base_link', 'balls': [
        {'type': 'red', 'x': supply['x'], 'y': supply['y'], 'z': radius}]}))
    spawner = GazeboBallSpawner(parameter_overrides=[
        Parameter('scenario', value=str(scenario)), Parameter('court_config', value=str(court_path)),
        Parameter('world', value=args.world), Parameter('base_z_in_gazebo', value=args.base_z),
        Parameter('remove_models', value=['wood_cube_5cm'] + OTHER_BALLS)])
    tracker = BallTracker(args.world, args.base_z)

    rows = []
    total = len(args.targets) * args.repeats
    with out.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['target_x', 'target_y', 'repeat', 'success', 'style', 'direction', 'speed',
                         'release_tilt', 'expected_spread', 'landing_x', 'landing_y', 'final_x', 'final_y',
                         'error', 'landing_error', 'message'])
        for n, ((tx, ty), repeat) in enumerate(itertools.product(args.targets, range(args.repeats)), 1):
            spawner.run()
            time.sleep(1.0)
            tracker.clear()
            goal = ThrowBall.Goal(aim=True, style=STYLES[args.style])
            goal.ball = Ball(type=Ball.TYPE_RED, diameter=2 * radius, confidence=1.0)
            goal.ball.position.x, goal.ball.position.y, goal.ball.position.z = supply['x'], supply['y'], radius
            goal.target.x, goal.target.y = tx, ty
            future = client.send_goal_async(goal)
            rclpy.spin_until_future_complete(node, future)
            res_future = future.result().get_result_async()
            rclpy.spin_until_future_complete(node, res_future, timeout_sec=180.0)
            res = res_future.result().result if res_future.done() else None
            end = time.monotonic() + 2.0   # 転がって止まるのを待つ
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.05)
            samples = tracker.get()
            lx, ly = find_landing(samples, radius)
            fx, fy = samples[-1][1:3] if samples else (math.nan, math.nan)
            ok = bool(res and res.success)
            error = math.hypot(fx - tx, fy - ty)
            row = [tx, ty, repeat, ok, STYLE_NAMES.get(res.style, '?') if res else '?',
                   res.direction if res else math.nan, res.swing_speed if res else math.nan,
                   res.release_tilt if res else math.nan, res.expected_spread if res else math.nan,
                   lx, ly, fx, fy, error, math.hypot(lx - tx, ly - ty), res.message if res else 'タイムアウト']
            writer.writerow(row)
            f.flush()
            rows.append(row)
            if ok:
                print(f'[{n}/{total}] 目標 ({tx:.3f}, {ty:.3f}): {row[4]} 向き {math.degrees(row[5]):+.1f}° '
                      f'速さ {row[6]:.2f} 離す角度 {row[7]:+.2f} → 落下 ({lx:.3f}, {ly:.3f}) '
                      f'止まった位置 ({fx:.3f}, {fy:.3f}) ずれ {error * 100:.1f} cm', flush=True)
            else:
                print(f'[{n}/{total}] 目標 ({tx:.3f}, {ty:.3f}): 失敗: {row[-1]}', flush=True)

    ok_rows = [r for r in rows if r[3] and not math.isnan(r[13])]
    print(f'\n記録: {out}')
    if ok_rows:
        for name, i in (('止まった位置', 13), ('最初に落ちた位置', 14)):
            errors = [r[i] for r in ok_rows]
            print(f'成功 {len(ok_rows)}/{len(rows)} 回: {name}と目標のずれ 平均 '
                  f'{100 * sum(errors) / len(errors):.1f} cm、最大 {100 * max(errors):.1f} cm')
    tracker.close()
    spawner.destroy_node()
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
