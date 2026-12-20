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

### 投球制御を改造する

まず、どこを狙うかを変えるのか、その位置までどう投げるかを変えるのかを分けます。ジャックに対する狙いは `boccia_game`、狙いを投球条件に変換してアームを動かす部分は `boccia_manipulation` にあります。

| 変更したい処理 | 読むファイル |
|---|---|
| 手番ごとに狙いと投げ方を選ぶ | [match_node.py](boccia_game/boccia_game/match_node.py)、[selection.py](boccia_game/boccia_game/selection.py)、[strategy_policy.py](boccia_game/boccia_game/strategy_policy.py) |
| 球をつかんで投げる一連の処理 | [ThrowBall.action](boccia_interfaces/action/ThrowBall.action) とサーバの [move_ball_server.py](boccia_manipulation/boccia_manipulation/move_ball_server.py) |
| 狙う座標から投げ方、速さ、離す角度、向きを求める | [targeting.py](boccia_manipulation/boccia_manipulation/targeting.py) の `aim` |
| 加速・定速・減速の軌道を計算する | [throw_math.py](boccia_manipulation/boccia_manipulation/throw_math.py) の `plan_swing`。定速区間で指を開く |
| 測定した停止位置から投球表を作る | [make_throw_table.py](boccia_manipulation/boccia_manipulation/make_throw_table.py) と `targeting.py` の `make_entries` |

投球表は [Gazebo 用](boccia_manipulation/config/throw_table.yaml) と [実機用](boccia_manipulation/config/throw_table_real.yaml) に分かれています。`aim` は投げ方と離す角度ごとに、目標距離を挟む 2 点から速さを補間し、横ずれの分だけ向きを補正します。停止位置を使うと、着地後に転がる距離も含めて狙えます。

実機用の表は暫定版です。上投げの 1.5、2.0 rad/s は実機で各 1 回測り、ほかの条件には Gazebo の値を使っています。球や床を変えるときは [測定条件と CSV](../../../docs/data/README.md) を確認し、[実機の手順](../../../docs/real_robot.md) に沿って測り直してください。

### 投げ方と届く距離

[`ThrowBall`](boccia_interfaces/action/ThrowBall.action) の `style` で投げ方を指定します。`aim: true` では狙う位置から投球条件を選びます。以下は 2026-12-07 に Gazebo で机から床へ投げたときの、成功した各投球の停止位置 `final_x, final_y` から求めた根元までの水平距離です。

| 投げ方 | 水平距離 | 出典 |
|---|---|---|
| 上投げ（`overhand`） | 0.51〜1.53 m | [sim_desk_overhand_20261207.csv](../../../docs/data/sim_desk_overhand_20261207.csv) |
| テイクバックの下投げ（`pendulum`） | 0.66〜0.97 m | [sim_desk_pendulum_20261207.csv](../../../docs/data/sim_desk_pendulum_20261207.csv) |
| サイドスロー（`sidearm`） | 0.91〜1.59 m | [sim_desk_sidearm_20261207.csv](../../../docs/data/sim_desk_sidearm_20261207.csv) |

Gazebo の [狙いの表](boccia_manipulation/config/throw_table.yaml) はこの 3 ファイルから作っています。実機の記録も [docs/data](../../../docs/data/README.md) にあります。新旧の配置の違いは [測定と学習結果](../../../docs/results.md) を参照してください。

### ブラウザで操作する

Gazebo または実機のノードを起動してから、別のターミナルで画面と rosbridge を起動します。Gazebo は `use_look:=false use_sim_time:=true` を付けます。

```bash
ros2 launch boccia_bringup match_web.launch.py
```

[http://localhost:8080](http://localhost:8080) にコート、残り球、手番、暫定得点、狙いと投げ方が出ます。Gazebo ではコートをクリックして人の球を置き、「人が投げた」を押します。実機では人が投げ終わってから押します。

見に行けない、ジャックが見えない、投球に失敗したなどの場合は一時停止します。理由を直して「再開する」を押します。失敗した球が手を離れていたら「投げたことにする」で数えてから再開できます。「試合を中断」で動作の取り消しが終わると、次の試合を始められます。操作と対応する ROS サービスは [試合のルール](../../../docs/match_rules.md#操作ブラウザのボタンとサービス) を参照してください。

### 学習した作戦を使う

リポジトリに [試合用の方針](boccia_game/policies/strategy_v1.npz) が入っています。2026 年 12 月 14 日に学習した 3 本のうち、seed 0 の `strategy_20261214_135446` です。初回は再学習もファイルのコピーも不要です。

[ビルドと環境の読み込み](../../../README.md#ここから始める) を済ませたら、次のコマンドでモデルの配置を確認します。表示されない場合は、`boccia_game` をビルドしたワークスペースを読み込んでいるか確かめます。

```bash
ls "$(ros2 pkg prefix boccia_game)/share/boccia_game/policies/strategy_v1.npz"
```

ターミナル 1 で学習した作戦を指定します。

```bash
ros2 launch boccia_bringup gazebo.launch.py strategy:=learned \
  scenario:="$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_match.yaml"
```

ターミナル 2 で `ros2 launch boccia_bringup match_web.launch.py use_look:=false use_sim_time:=true` を実行し、[試合画面](http://localhost:8080) を開きます。

学習した狙いがコート外や到達範囲外なら、試合ノードはルールで選び直します。また、`auto` で `ensure_all_styles` が有効なときは、未使用の投げ方を優先します。MuJoCo での勝率を比較する場合は、[専用の評価手順](../../../mujoco/README.md#学習と評価) を使ってください。

## ボールの位置を確かめる

- Gazebo は既定で球の位置を `/boccia/balls` に出します。`gazebo.launch.py camera:=true` ではシミュレーションのカメラ画像から検出し、正解の位置は `/boccia/balls_truth` に出します。
- 実機では手首の RealSense D435i で見に行きます。`/boccia/look` を呼ぶと検出結果を `/boccia/seen_balls` に出します。12 月 19 日の実機戦では、置き場の上とコート手前の 2 姿勢を使いました。姿勢の候補は [plan_look_poses.py](../../../docs/tools/plan_look_poses.py) で計算できます。[実機の手順](../../../docs/real_robot.md) に従って動作を確認します。
- アームなしで画像処理だけを試すには、次のコマンドで合成画像を使います。検出結果を直接流す場合は `dummy_l0.launch.py with_arm:=false` を使います。

```bash
ros2 launch boccia_bringup dummy_l1.launch.py with_arm:=false
# 別のターミナル
ros2 topic echo /boccia/balls
```

## ライセンス

このディレクトリのコードは Apache License 2.0 です（各 `package.xml`）。ロボットのモデルは株式会社アールティの非商用使用許諾規約に従います。詳しくは [ルートの README](../../../README.md#ライセンス) を参照してください。
