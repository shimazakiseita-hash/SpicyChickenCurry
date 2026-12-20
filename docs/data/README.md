# 投球と転がりの測定データ

2026 年 12 月 7 日の記録です。`real_` は実機、`sim_` は Gazebo での測定です。投球の前後で何を変えたかは [実験結果](../results.md) にまとめています。

## 机から床への投球

| 投げ方 | 実機 | Gazebo | Gazebo の初期配置 |
|---|---|---|---|
| 上投げ（`overhand`） | [実機の CSV](real_desk_overhand_20261207.csv) | [Gazebo の CSV](sim_desk_overhand_20261207.csv) | [配置](sim_desk_overhand_20261207.scenario.yaml) |
| 下投げ（`pendulum`） | [実機の CSV](real_desk_pendulum_20261207.csv) | [Gazebo の CSV](sim_desk_pendulum_20261207.csv) | [配置](sim_desk_pendulum_20261207.scenario.yaml) |
| 横投げ（`sidearm`） | [実機の CSV](real_desk_sidearm_20261207.csv) | [Gazebo の CSV](sim_desk_sidearm_20261207.csv) | [配置](sim_desk_sidearm_20261207.scenario.yaml) |

[横投げで指を開く指令を早めた試験](real_desk_sidearm_lead_20261207.csv) と [上投げの軌道を測った試験](sim_arc_overhand_20261207.csv) は別の記録です。Gazebo での転がし方の比較には [sim_roll](sim_roll_20261207.csv)、[sim_roll_reach28](sim_roll_reach28_20261207.csv)、[sim_roll_wide](sim_roll_wide_20261207.csv) があります。坂を使った実物の転がりの測定とは区別します。

## CSV の読み方

1 行が 1 投です。位置はアームの根元を基準に、前方が x、左が y です。

| 列 | 意味 |
|---|---|
| `style`、`speed`、`release_tilt` | 投げ方、振る速さ（rad/s）、離す角度の設定（rad） |
| `direction`、`lead` | 投げる向き（rad）、指を開く指令を早める時間（秒） |
| `success`、`status` | 成否と記録の状態。`status` があるときは `ok` を使う |
| `landing_x`、`landing_y` | 着地位置（m） |
| `final_x`、`final_y` | 転がって止まった位置（m）。`nan` は測定値がない欄 |

## 上投げの 0.93 m と 0.90 m を確かめる

リポジトリのルートで実行します。追加パッケージは不要です。発表で比較した上投げは、速さ 2.0 rad/s、離す角度・向き・指令の前倒しがすべて 0 の条件です。

```bash
python3 - <<'PY'
import csv
from math import hypot, isfinite
from statistics import mean

for source in ('sim', 'real'):
    path = f'docs/data/{source}_desk_overhand_20261207.csv'
    points = []
    with open(path, encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            if row['success'] != 'True' or row.get('status', 'ok') != 'ok':
                continue
            if float(row['speed']) != 2.0 or any(
                float(row[k]) != 0 for k in ('release_tilt', 'direction', 'lead')
            ):
                continue
            x, y = float(row['final_x']), float(row['final_y'])
            if isfinite(x) and isfinite(y):
                points.append((x, y))
    xs, ys = zip(*points)
    print(f'{source}: {len(points)} 投, {hypot(mean(xs), mean(ys)):.2f} m')
PY
```

出力は `sim: 2 投, 0.93 m` と `real: 1 投, 0.90 m` です。停止位置の x と y をそれぞれ平均し、原点からその点までの水平距離を求めています。実機は 1 投なので、この記録から同じ条件でのばらつきは分かりません。

## Gazebo の投球表を作り直す

[ROS 2 のビルドと環境の読み込み](../../README.md#ここから始める) の後、リポジトリのルートで実行します。出力先は作業用の一時ディレクトリです。

```bash
out_dir=$(mktemp -d)
ros2 run boccia_manipulation make_throw_table \
  docs/data/sim_desk_overhand_20261207.csv \
  docs/data/sim_desk_pendulum_20261207.csv \
  docs/data/sim_desk_sidearm_20261207.csv \
  --position final --min-count 2 --out "$out_dir/throw_table.yaml"
echo "$out_dir/throw_table.yaml"
```

[集計処理](../../ros2_ws/src/boccia/boccia_manipulation/boccia_manipulation/targeting.py) は、指令を早めた投球を除き、向きの違いを補正して投げ方・離す角度・速さごとに停止位置をまとめます。出力した `entries` を [Gazebo 用の表](../../ros2_ws/src/boccia/boccia_manipulation/config/throw_table.yaml) と比べてください。[実機用の表](../../ros2_ws/src/boccia/boccia_manipulation/config/throw_table_real.yaml) には Gazebo の値も含まれるため、実機の CSV だけから同じ表は作れません。

新たに測るときは、測定条件と日付が分かる名前で CSV を保存し、配置、球の直径と重さ、測定方法も一緒に残してください。
