"""実機で投球を何回も試し、ボールが止まった位置を記録するスクリプト (Gazebo の throw_sweep の実機版).

real.launch.py (アーム動作と、手首のカメラの /boccia/look) を起動した状態で使う.
Gazebo と違ってボールを自動で置き直せないので、1 回ごとに人がボールを置き場に置いて Enter を押す.

  ros2 run boccia_manipulation real_throw_sweep --speeds 1.0 1.5 2.0 --release-tilts 0.0 -0.15 --repeats 3

1 回の流れ:
  1. 人がボールを置き場 (court.yaml の supply、--ball-x/--ball-y で変えられる) に置き、コートを空にして Enter
  2. ロボットが投げる (向き 0. aim は使わない)
  3. --settle 秒待ってから /boccia/look で見に行き、コートの中にある自分のボールの位置を記録する
     (コートの中にボールが 1 個だけになるよう、毎回片付けてから次へ)
  4. 人がボールを拾って、次へ

記録 (CSV) は失敗した回も含め、結果を status に書く. 実機では最初に台に触れた位置は測れないので、
landing_x, landing_y は nan にする. 止まった位置から make_throw_table で狙いの表を作れる:
  ros2 run boccia_manipulation make_throw_table real.csv --out .../throw_table_real.yaml --note "実機 (日付)"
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
from boccia_interfaces.msg import Ball, BallArray
from rclpy.action import ActionClient
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_srvs.srv import Trigger

STYLES = {'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND, 'roll': ThrowBall.Goal.STYLE_ROLL,
          'pendulum': ThrowBall.Goal.STYLE_PENDULUM,
          'sidearm': ThrowBall.Goal.STYLE_SIDEARM}


def inside(x, y, court):
    c = court['court']
    return (c['origin']['x'] <= x <= c['origin']['x'] + c['length']
            and c['origin']['y'] <= y <= c['origin']['y'] + c['width'])


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--speeds', type=float, nargs='+', help='投げる速さ (転がしは m/s、振って投げるときは rad/s)')
    parser.add_argument('--release-tilts', type=float, nargs='+')
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--leads', type=float, nargs='+', default=[0.0],
                        help='指を開く指令を何秒早めるか (release_lead)。離すのが遅れて狙いがずれるときに使う')
    parser.add_argument('--direction-deg', type=float,
                        help='投げる向き [度] (サイドスローは既定 40、ほかは 0)')
    parser.add_argument('--style', choices=list(STYLES), default='overhand',
                        help='実機の下投げは肘が過負荷になったので、遅い速さだけにすること')
    parser.add_argument('--settle', type=float, default=3.0, help='投げたあと、見に行くまで待つ時間 [s]')
    parser.add_argument('--ball-x', type=float, default=None, help='ボールを置く位置 (省略すると court.yaml の supply)')
    parser.add_argument('--ball-y', type=float, default=None)
    parser.add_argument('--out', default='')
    parser.add_argument('--look', action='store_true',
                        help='座標を決めずに、1 球ごとに /boccia/look で見に行き、置き場 (supply_area) に見えた自分のボールのうち、根元に一番近いものをつかむ')
    parser.add_argument('--manual', action='store_true',
                        help='止まった位置をカメラで見に行かず、巻き尺で測って入力する (床のコートを見る姿勢がまだ無いとき)')
    args, ros_args = parser.parse_known_args()
    roll = args.style == 'roll'
    pendulum = args.style == 'pendulum'
    sidearm = args.style == 'sidearm'
    direction = math.radians(args.direction_deg if args.direction_deg is not None else
                             40.0 if sidearm else 0.0)
    if args.speeds is None and sidearm:
        args.speeds = [1.0, 1.5, 2.0]
    if args.speeds is None:
        args.speeds = [2.0, 2.5] if pendulum else [0.2, 0.3] if roll else [1.0, 1.5, 2.0]
    if roll or sidearm:
        args.release_tilts = [0.0]
    elif args.release_tilts is None:
        args.release_tilts = [-1.25] if pendulum else [0.0]

    court = yaml.safe_load((Path(get_package_share_directory('boccia_bringup')) / 'config' / 'court.yaml').read_text())
    red = court['team_color'] == 'red'
    team = Ball.TYPE_RED if red else Ball.TYPE_BLUE
    radius = court['ball']['diameter'] / 2
    bx = args.ball_x if args.ball_x is not None else court['supply']['x']
    by = args.ball_y if args.ball_y is not None else court['supply']['y']
    out = Path(args.out or f'real_throw_sweep_{datetime.now():%Y%m%d_%H%M%S}.csv')

    rclpy.init(args=ros_args)
    node = rclpy.create_node('real_throw_sweep')
    seen = {}
    node.create_subscription(BallArray, '/boccia/seen_balls', lambda m: seen.__setitem__('msg', m),
                             QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
    throw = ActionClient(node, ThrowBall, '/boccia/throw_ball')
    look = node.create_client(Trigger, '/boccia/look')
    if not throw.wait_for_server(timeout_sec=30.0) or (
            (args.look or not args.manual) and not look.wait_for_service(timeout_sec=30.0)):
        raise SystemExit('/boccia/throw_ball と /boccia/look が見つかりません (real.launch.py を起動してください)')

    def spin_until(future, timeout):
        rclpy.spin_until_future_complete(node, future, timeout_sec=timeout)
        return future.result() if future.done() else None

    conditions = list(itertools.product(args.speeds, args.release_tilts, args.leads))
    total = len(conditions) * args.repeats
    print(f'{total} 回投げます. 記録: {out}')
    with out.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['speed', 'release_tilt', 'lead', 'repeat', 'success', 'actual_release_tilt',
                         'predicted_x', 'predicted_y', 'landing_x', 'landing_y', 'final_x', 'final_y',
                         'style', 'direction', 'message', 'status'])
        for n, ((speed, tilt, lead), repeat) in enumerate(itertools.product(conditions, range(args.repeats)), 1):
            motion = f'速さ {speed} m/s' if roll else f'速さ {speed} 離す角度 {tilt:+.2f}'
            motion += f' 早める {lead:.2f} s' if lead else ''
            where = 'ボール置き場にボールを置き' if args.look else f'ボールを ({bx:.2f}, {by:.2f}) に置き'
            input(f'\n[{n}/{total}] {motion}: {where}、コートを空にして Enter (やめるときは Ctrl+C) ')
            if args.look:   # 見に行って、置き場の自分のボールを探す (座標を固定しない)
                seen.pop('msg', None)
                looked = spin_until(look.call_async(Trigger.Request()), 120.0)
                t0 = time.monotonic()
                while 'msg' not in seen and time.monotonic() - t0 < 3.0:
                    rclpy.spin_once(node, timeout_sec=0.1)
                a = court['supply_area']
                mine = [b for b in seen['msg'].balls if b.type == team
                        and a['x_min'] <= b.position.x <= a['x_max'] and a['y_min'] <= b.position.y <= a['y_max']
                        ] if 'msg' in seen and looked and looked.success else []
                if not mine:
                    print('  置き場に自分のボールが見つかりません. 置き直して、もう一度 Enter')
                    writer.writerow([speed, tilt, lead, repeat, False, math.nan, math.nan, math.nan, math.nan, math.nan,
                                     math.nan, math.nan, args.style, 0.0, '置き場にボールが見つからない', 'not_found'])
                    f.flush()
                    continue
                pick = min(mine, key=lambda b: math.hypot(b.position.x, b.position.y))
                bx, by = pick.position.x, pick.position.y
                print(f'  見えたボール ({bx:.3f}, {by:.3f}) をつかみます')
            goal = ThrowBall.Goal(style=STYLES[args.style], direction=direction, swing_speed=speed, release_tilt=tilt,
                                  release_lead=lead)
            goal.ball = Ball(type=team, diameter=2 * radius, confidence=1.0)
            goal.ball.position.x, goal.ball.position.y, goal.ball.position.z = bx, by, radius
            handle = spin_until(throw.send_goal_async(goal), 30.0)
            result = spin_until(handle.get_result_async(), 180.0) if handle and handle.accepted else None
            res = result.result if result else None
            final = (math.nan, math.nan)
            if handle is None or (handle.accepted and result is None):
                status, message = 'timeout', 'タイムアウト'
            elif not handle.accepted:
                status, message = 'throw_failed', '投球を断られました'
            elif not res.success:
                status, message = 'throw_failed', res.message
            elif args.manual:
                message = res.message
                text = input('  止まった位置を、根元から x (前) y (左) [m] で入力 (例: 1.05 -0.03。測れなければ Enter): ').split()
                if len(text) == 2:
                    status, final = 'ok', (float(text[0]), float(text[1]))
                else:
                    status = 'not_found'
            else:
                message = res.message
                time.sleep(args.settle)
                seen.pop('msg', None)
                looked = spin_until(look.call_async(Trigger.Request()), 120.0)
                t0 = time.monotonic()
                while 'msg' not in seen and time.monotonic() - t0 < 3.0:
                    rclpy.spin_once(node, timeout_sec=0.1)
                on_court = [b for b in seen['msg'].balls if b.type == team
                            and inside(b.position.x, b.position.y, court)] if 'msg' in seen else []
                if not (looked and looked.success):
                    status = 'not_found'
                    message = f'見に行くのに失敗: {looked.message if looked else "タイムアウト"}'
                elif len(on_court) == 1:
                    status = 'ok'
                    final = (on_court[0].position.x, on_court[0].position.y)
                else:
                    status = 'ambiguous' if on_court else 'not_found'
                    message = f'コートの中に自分のボールが {len(on_court)} 個見えました (1 個のはず)'
            ok = status == 'ok'
            writer.writerow([speed, tilt, lead, repeat, ok, res.actual_release_tilt if res else math.nan,
                             res.predicted_landing.x if res else math.nan,
                             res.predicted_landing.y if res else math.nan,
                             math.nan, math.nan, *final, args.style, goal.direction, message, status])
            f.flush()
            if ok:
                angle = '' if roll else f', 指が開いた角度 {res.actual_release_tilt:+.3f}'
                print(f'  止まった位置 ({final[0]:.3f}, {final[1]:.3f}) 根元から {math.hypot(*final):.3f} m '
                      f'(予想 {res.predicted_landing.x:.3f}{angle})')
            else:
                print(f'  位置を測れませんでした: {message}')
    print(f'\n記録: {out}')
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
