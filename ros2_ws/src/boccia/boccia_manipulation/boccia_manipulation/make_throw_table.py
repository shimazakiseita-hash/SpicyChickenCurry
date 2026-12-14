"""throw_sweep の記録 (CSV) から、狙って投げるための表 (throw_table.yaml) を作る.

  ros2 run boccia_manipulation make_throw_table over.csv under.csv \\
      --out src/boccia/boccia_manipulation/config/throw_table.yaml --note "Gazebo 2026-10-26"

同じ条件で 2 回以上投げて落下位置が測れたものだけを表に入れる (1 回だけだとばらつきが分からない).
表の使い方は targeting.py.
"""

import argparse
import csv

import yaml

from boccia_manipulation.targeting import make_entries

HEADER = """\
# 狙って投げるための表 (make_throw_table で作った. 手で書き換えない)
#
# 向き 0 で投げたときのボールの位置 (同じ条件で count 回投げた平均。position が final なら止まった位置、
# landing なら最初に台に触れた位置)。
#   forward: 前への距離 (base_link の x) [m]、side: 横のずれ (y、左がプラス) [m]
#   spread: 平均からのずれの二乗平均 [m] (ばらつき)
# ThrowBall で aim: true のとき、move_ball_server がこの表を補間して投げ方を決める (targeting.py)。
# 実機・ボール・投げ方の設定 (move_ball.yaml) を変えたら、throw_sweep で測り直して作り直す。
"""
def main():
    parser = argparse.ArgumentParser(description='throw_sweep の CSV から throw_table.yaml を作る')
    parser.add_argument('csv', nargs='+', help='throw_sweep の記録')
    parser.add_argument('--out', required=True, help='書き出す yaml のパス')
    parser.add_argument('--note', default='', help='どこで測ったか (表の source に書く)')
    parser.add_argument('--min-count', type=int, default=2)
    parser.add_argument('--position', choices=['final', 'landing'], default='final',
                        help='final: 止まった位置 (転がる分も入る) / landing: 最初に台に触れた位置')
    args = parser.parse_args()
    rows = []
    for path in args.csv:
        with open(path, newline='') as f:
            rows += list(csv.DictReader(f))
    entries = make_entries(rows, args.position)
    used = [e for e in entries if e.count >= args.min_count]
    for e in entries:
        if e.count < args.min_count:
            print(f'除いた (成功 {e.count} 回): {e.style} 離す位置 {e.release_position:+.2f} 速さ {e.speed:.2f}')
    data = {'source': args.note, 'position': args.position, 'entries': [vars(e) for e in used]}
    with open(args.out, 'w') as f:
        f.write(HEADER + '\n')
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False, default_flow_style=None, width=200)
    print(f'{args.out} に {len(used)} 条件を書き出しました')
    for e in used:
        print(f'  {e.style:9s} 離す位置 {e.release_position:+.2f} 速さ {e.speed:.2f}: '
              f'距離 {e.reach:.3f} m 横 {e.side * 100:+.1f} cm ばらつき {e.spread * 100:.1f} cm ({e.count} 回)')
if __name__ == '__main__':
    main()
