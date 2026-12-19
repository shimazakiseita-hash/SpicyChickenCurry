# ミニボッチャ（boccia パッケージ群）

CRANE-X7 と人が、ボッチャのルールで 6 球ずつ投げる ROS 2 のシステムです。セットアップと最初の起動は [ルートの README](../../../README.md#ここから始める) を参照してください。

## 配置と設定

- アームを高さ 72 cm の机に固定し、根元を机の前の端から 10 cm 内側に置きます。
- 座標は `base_link`（アームの根元）が基準です。x が正面、y が左、z が上。床のコートは x 0.60〜1.50 m、y −0.50〜+0.50 m、z −0.72 m です。ジャックは根元から前へ約 1.1 m に置きます。
- ロボットのボールは机の上、根元の左に 3 個ずつ 2 列で並べます（`court.yaml` の `supply_slots`。x 0.03 / −0.06 / −0.15 m、y 0.28 / 0.40 m）。試合では、カメラで探さずにこの順に取ります。ボールは直径 75 mm・210 g です。コート、置き場、球数、色は [court.yaml](boccia_bringup/config/court.yaml) で管理し、MuJoCo も同じ設定を読みます。

| パッケージ | 役割 |
|---|---|
| `boccia_bringup` | 起動とコートの共通設定 |
| `boccia_interfaces` | ボールのメッセージ、`MoveBall` と `ThrowBall` の定義 |
| `boccia_perception` | 色でボールを見つけ、カメラの情報と TF から位置を求める |
| `boccia_manipulation` | MoveIt で見に行く、つかむ、投げる |
| `boccia_game` | 手番・作戦・得点の判断とブラウザ画面 |
| `boccia_sim` | Gazebo のコートと球、検出を試すためのダミーデータ |

## ロボットと人の試合

`match_node` が [試合のルール](../../../docs/match_rules.md) に従い、ジャックに一番近い球が遠い側に次の手番を渡します。ロボットはボールの位置を確かめ、狙いと投げ方を決め、`/boccia/throw_ball` を呼びます。混んでいても狙いの条件を少しずつゆるめて投げます。最後の候補はジャックです。残り球数は投球の記録で数えます。

| 設定 | 値 | 動き |
|---|---|---|
| `style_mode` | `auto`（既定） | 手前の球が邪魔ならサイドスロー、狙いが近ければ下投げ、遠ければ上投げ。`ensure_all_styles`（既定 true）のとき、最初の 3 球ではまだ使っていない投げ方を優先する |
| `style_mode` | `rotate` | 上投げ → テイクバックの下投げ → サイドスローの順に使う。その投げ方で狙える場所が無いときは次を試す |
| `style_mode` | `overhand` / `pendulum` / `sidearm` | 投げ方を個別に指定する |
| `strategy` | `rule`（既定） | ジャックの近くで、他の球を避けて届く位置を探す |
| `strategy` | `learned` | 学習した方策から投げ方と狙いを求める。狙いがコート外か届かないときはルールで選び直す |

`style_mode` と `strategy` は Gazebo を起動する側に指定します。Gazebo での起動コマンドは [ルートの README](../../../README.md#ここから始める) にあります。

### 投げ方と届く距離

[`ThrowBall`](boccia_interfaces/action/ThrowBall.action) の `style` で投げ方を指定します。`aim: true` では狙う位置から投球条件を選びます。以下は 2026-12-07 に Gazebo で机から床へ投げたときの、成功した各投球の停止位置 `final_x, final_y` から求めた根元までの水平距離です。

| 投げ方 | 水平距離 | 出典 |
|---|---|---|
| 上投げ（`overhand`） | 0.51〜1.53 m | [sim_desk_overhand_20261207.csv](../../../docs/data/sim_desk_overhand_20261207.csv) |
| テイクバックの下投げ（`pendulum`） | 0.66〜0.97 m | [sim_desk_pendulum_20261207.csv](../../../docs/data/sim_desk_pendulum_20261207.csv) |
| サイドスロー（`sidearm`） | 0.91〜1.59 m | [sim_desk_sidearm_20261207.csv](../../../docs/data/sim_desk_sidearm_20261207.csv) |

Gazebo の [狙いの表](boccia_manipulation/config/throw_table.yaml) はこの 3 ファイルから作っています。実機の記録も [docs/data](../../../docs/data/README.md) にあります。旧配置の測定は [過去の測定と学習結果](../../../docs/results.md) を参照してください。

### ブラウザで操作する

Gazebo または実機のノードを起動してから、別のターミナルで画面と rosbridge を起動します。Gazebo は `use_look:=false use_sim_time:=true` を付けます。

```bash
ros2 launch boccia_bringup match_web.launch.py
```

[http://localhost:8080](http://localhost:8080) にコート、残り球、手番、暫定得点、狙いと投げ方が出ます。Gazebo ではコートをクリックして人の球を置き、「人が投げた」を押します。実機では人が投げ終わってから押します。

見に行けない、ジャックが見えない、投球に失敗したなどの場合は一時停止します。理由を直して「再開する」を押します。失敗した球が手を離れていたら「投げたことにする」で数えてから再開できます。「試合を中断」で動作の取り消しが終わると、次の試合を始められます。操作と対応する ROS サービスは [試合のルール](../../../docs/match_rules.md#操作ブラウザのボタンとサービス) を参照してください。

### 学習した作戦を使う

[MuJoCo の手順](../../../mujoco/README.md) で現行の 6 球用の方策を書き出します。`strategy:=learned` で起動する場合、`match_node` は既定で `boccia_game` のインストール先の `share/boccia_game/policies/strategy_v1.npz` を読みます。書き出した方策をこの名前でインストール先に置いてから Gazebo を起動します。

```bash
ros2 launch boccia_bringup gazebo.launch.py strategy:=learned \
  scenario:="$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_match.yaml"
```

画面は上と同じ Gazebo 用の設定で起動します。

## ボールの位置を確かめる

- Gazebo は既定で球の位置を `/boccia/balls` に出します。`gazebo.launch.py camera:=true` ではシミュレーションのカメラ画像から検出し、正解の位置は `/boccia/balls_truth` に出します。
- 実機では手首の RealSense D435 で見に行きます。`/boccia/look` を呼ぶと検出結果を `/boccia/seen_balls` に出します。今の見る姿勢は [plan_look_poses.py](../../../docs/tools/plan_look_poses.py) で計算した候補で、実機では未確認です。[実機の手順](../../../docs/real_robot.md) に従って動作を確認します。
- アームなしで画像処理だけを試すには、次のコマンドで合成画像を使います。検出結果を直接流す場合は `dummy_l0.launch.py with_arm:=false` を使います。

```bash
ros2 launch boccia_bringup dummy_l1.launch.py with_arm:=false
# 別のターミナル
ros2 topic echo /boccia/balls
```

## ライセンス

このディレクトリのコードは Apache License 2.0 です（各 `package.xml`）。ロボットのモデルは株式会社アールティの非商用使用許諾規約に従います。詳しくは [ルートの README](../../../README.md#ライセンス) を参照してください。
