# MuJoCo（学習用シミュレーション）

MuJoCo ではミニボッチャの作戦と CRANE-X7 の到達動作を学習できます。ボッチャは [作戦の学習](#ミニボッチャの作戦どこに投げるか) から始めます。

```
mujoco/
├── models/crane_x7/
│   ├── crane_x7.xml   # ロボット本体（urdf_to_mjcf.py で各自生成。git 管理外）
│   └── scene.xml      # 床・照明・目標表示つきのシーン（同上。これを読み込む）
├── envs/
│   ├── boccia_strategy.py  # ミニボッチャの試合環境
│   └── crane_x7_reach.py  # 到達タスクの Gymnasium 環境
├── train_strategy.py  # 作戦を学習
├── eval_strategy.py   # 相手と手番ごとに評価
├── export_strategy.py # ROS 用の方針を書き出す
├── train_reach.py     # 到達タスクを PPO で学習
├── export_policy.py   # 学習結果を ROS ノード用の policy.npz に書き出す
├── eval_reach.py      # policy.npz を MuJoCo で評価・表示
├── policies/          # チームで共有する学習済み方策
│   └── reach_v1.npz
├── runs/              # 学習結果の出力先（git 管理外）
└── tools/
    └── urdf_to_mjcf.py  # crane_x7_description の xacro → MJCF 変換
```

## セットアップ

リポジトリのルートで実行します。`python3-venv` が必要です（`sudo apt install python3-venv`）。

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
```

次に、CRANE-X7 のモデル（`models/crane_x7/crane_x7.xml` と `scene.xml`）を作ります。
このモデルはアールティの URDF・メッシュ（非商用使用許諾規約）から作るので、git には入れていません。
先に ROS のワークスペースをビルドしておきます（[README の 1.](../README.md#1-環境構築初回は数十分)）。

```bash
source /opt/ros/lyrical/setup.bash
source ros2_ws/install/setup.bash
.venv/bin/python mujoco/tools/urdf_to_mjcf.py
```

`--system-site-packages` を付けるのは、同じ Python から ROS の `rclpy` なども使えるようにするためです。
PyTorch は CPU 版です。

## ミニボッチャの作戦（どこに投げるか）

床のコートで、ロボットと相手が 6 球ずつ投げる 1 エンドを繰り返します。寸法と球数は ROS と共通の [court.yaml](../ros2_ws/src/boccia/boccia_bringup/config/court.yaml) から読みます。MuJoCo では床と球の動きを計算し、上投げ（`overhand`）、テイクバックの下投げ（`pendulum`）、サイドスロー（`sidearm`）で落下と転がり方を変えます。

| 項目 | 内容 |
|---|---|
| 観測（41 次元） | ジャックの位置、両側の残り球数、ロボットが先攻かどうか、各側最大 6 球のコート内の球の情報 |
| 行動（3 次元） | 投げ方、ジャックから見た角度、ジャックからの距離 |
| 1 ステップ | ロボットの 1 球。次のロボットの番まで相手モデルが投げる |
| 報酬 | 既定ではエンド終了時の得点。勝てば正、負ければ負、引き分けは 0 |

手番と得点は [ミニボッチャのルール](../docs/match_rules.md) に従います。学習中にジャックが場外に出たら得点 0 で終了します。

### 学習と評価

[セットアップ](#セットアップ) を済ませ、リポジトリのルートで実行します。試合で使うだけなら、[同梱の方針を Gazebo で読み込む手順](../ros2_ws/src/boccia/README.md#学習した作戦を使う) に進んでください。

#### 何を比べるか

[学習環境](envs/boccia_strategy.py) は [Gazebo での測定](../docs/data/README.md) から作った投げ方ごとの距離と転がりのモデル（`ROBOT_THROWS`）を使い、球と床の動きを計算します。学習するのは投げ方の選択と狙う位置です。アームの関節軌道は学習しません。

- **ルールで狙う上投げ**は、ジャックのロボット側 8.5 cm 手前から、左右に 30 度刻みで候補を探します。半径は 1 倍、1.5 倍、2 倍の順です。コート内で届き、転がる区間の近くにジャックや他の球がない点を選びます。候補がなければジャックの手前を狙います。狙いの選び方は ROS の [selection.py](../ros2_ws/src/boccia/boccia_game/boccia_game/selection.py) と共通です。
- **学習した作戦**は、上投げ・下投げ・横投げの選択も含みます。この比較だけでは、狙う場所を変えた効果と投げ方を変えた効果は切り分けられません。

#### 12 月 14 日と同じ条件で学習する

[train_strategy.py](train_strategy.py) で PPO を使います。`mixed` は試合ごとに相手を変えます。1 ステップはロボットの 1 球です。各 50 万球、並列 6 環境で学習し、距離差を報酬に加える `--shaping` は指定しません。

```bash
for seed in 0 1 2; do
  .venv/bin/python mujoco/train_strategy.py --opponent mixed --steps 500000 --envs 6 --seed "$seed" || break
done
```

各回の最後に表示される `mujoco/runs/strategy_日時` を控えます。フォルダ内の `config.json` で学習 seed と条件を確認できます。

#### 相手別・先攻後攻別に評価する

[eval_strategy.py](eval_strategy.py) に、学習結果のフォルダを 1 つずつ渡します。下の `YYYYMMDD_HHMMSS` は自分の出力先に置き換えます。評価の seed は学習時の seed と区別し、3 回とも 1000 に固定します。

```bash
run_dir=mujoco/runs/strategy_YYYYMMDD_HHMMSS
.venv/bin/python mujoco/eval_strategy.py "$run_dir" --games 200 --seed 1000
```

評価には `model.zip` と `vecnormalize.pkl` が必要です。ROS 用の `.npz` はこのコマンドの入力には使えません。学習前にルールとランダムだけを確認するには、`"$run_dir"` を省きます。

各行の勝率は得点が正の試合数を 200 で割った値です。相手と先攻・後攻をそろえ、学習 seed 0・1・2 の勝率を平均します。出力の「ランダム」はロボットの作戦で、相手欄の `random` とは別です。

#### ROS 用に書き出す

上で選んだ学習結果を [export_strategy.py](export_strategy.py) で書き出します。

```bash
.venv/bin/python mujoco/export_strategy.py "$run_dir"
```

出力先は `$run_dir/policy.npz` です。リポジトリに同梱した [strategy_v1.npz](../ros2_ws/src/boccia/boccia_game/policies/strategy_v1.npz) は seed 0（`strategy_20261214_135446`）の方針です。ファイルに記録された学習時のコミットは [ca0c546](https://github.com/shimazakiseita-hash/SpicyChickenCurry/commit/ca0c546cbeecf66a2bd56f62ea7a7b67e7db8de6) です。[試合ノード](../ros2_ws/src/boccia/boccia_game/boccia_game/match_node.py) が読むファイルは `strategy_policy` パラメータで指定します。

### 結果 (2026-12-14)

各条件 200 試合。平均得点はロボット側から見た符号付きの値です。学習した作戦の勝率は、発表スライドに掲載した 3 シード平均（整数表示）と、各シードの最小〜最大を併記しています。

| 相手 | 手番 | ルールの平均得点 | 学習後の平均得点 | ルールの勝率 | 学習後の勝率（平均） | 学習後の勝率（範囲） |
|---|---|---:|---:|---:|---:|---:|
| 寄せる相手 (`heuristic`) | 先攻 | +0.81 | +0.98 | 90% | 98% | 97〜98% |
| 寄せる相手 (`heuristic`) | 後攻 | −0.64 | −0.32 | 20% | 35% | 32〜38% |
| ジャック狙い (`jack`) | 先攻 | +1.04 | +2.18 | 100% | 100% | 100% |
| ジャック狙い (`jack`) | 後攻 | −0.46 | −0.07 | 27% | 43% | 39〜46% |
| ランダム (`random`) | 先攻 | +0.90 | +1.23 | 94% | 100% | 100% |
| ランダム (`random`) | 後攻 | −0.17 | +0.24 | 40% | 61% | 59〜62% |

後攻の勝率は表の順に 15、16、21 ポイント上がりました。どの相手でも先攻より後攻の改善幅が大きく、後攻で勝率が 50% を超えたのは `random` 戦だけでした。先攻の `jack` 戦は両方とも勝率 100% で、平均得点に差が出ました。

この評価は MuJoCo 内の結果です。12 月 19 日に実機で使ったのは学習した狙い方で、投げ方は上投げに限りました。実機での勝率の差は検証していません。

旧環境（3 球、机の上のコート）の評価は [過去の測定と学習結果](../docs/results.md) に残しています。

## 到達タスク（学習 → Gazebo で見せる）

手先（指先の間）を、ロボット前方のランダムな目標位置に 5 秒以内で近づけるタスクです。

| 項目 | 内容 |
|---|---|
| 行動 | アーム 7 関節の目標角度の変化量（1 ステップ最大 0.05 rad、20 Hz） |
| 観測 | 関節角・関節速度・手先位置・目標位置・手先→目標（すべて `base_link` 座標系） |
| 報酬 | −（手先と目標の距離）− 小さな行動ペナルティ − 自分や床への接触ペナルティ |
| 目標の範囲 | x 0.15〜0.40 m、y −0.25〜0.25 m、z 0.05〜0.45 m（`base_link` 基準） |

`reach_v1.npz` の成績（300 万ステップ、約 10 分）:
- MuJoCo: 成功率（誤差 20 mm 未満）100%、誤差の中央値 0.9 mm
- Gazebo: 10 回中 10 回が 20 mm 未満（1〜11 mm）

### 学習する

```bash
.venv/bin/python mujoco/train_reach.py                      # 300 万ステップなら --steps 3000000
.venv/bin/python mujoco/eval_reach.py mujoco/runs/reach_<日時>/policy.npz            # 成功率を表示
.venv/bin/python mujoco/eval_reach.py mujoco/runs/reach_<日時>/policy.npz --viewer   # 動きを見る
```

学習の経過は `mujoco/runs/reach_<日時>/progress.csv` の `reach/success_rate` で見られます。
良い結果が出てチームで共有したいときは、`policy.npz` を `mujoco/policies/` にコピーしてコミットしてください。

### Gazebo で動かす

```bash
# ターミナル1
ros2 launch crane_x7_gazebo crane_x7_with_table.launch.py
# ターミナル2
ros2 launch crane_x7_rl reach_demo.launch.py policy_path:=$PWD/mujoco/policies/reach_v1.npz
```

直立姿勢に戻る → 目標（黄色い球）が現れる → 5 秒かけて手先を目標へ、を繰り返します。ログに毎回の到達誤差が出ます。
ノード（`ros2_ws/src/crane_x7_rl`）は numpy だけで推論するので、`.venv` なしで動きます。

### 実機で動かす

**実機ではまだ試していません。** 実機用の launch を仮想モーター（`use_mock_components:=true`）で動かし、ノードとの接続までは確認済みです。

初めて動かす前の準備（1 回だけ）:

```bash
sudo usermod -aG dialout $USER   # USB シリアルを使う権限。反映には再ログインが必要
```

動かす手順:

```bash
# ターミナル1: 実機の制御 + MoveIt（まず実機をつながずに use_mock_components:=true で試すと安全）
ros2 launch crane_x7_examples demo.launch.py port_name:=/dev/ttyUSB0
# ターミナル2: 方策を動かす（実機には /clock が無いので use_sim_time:=false が必須）
ros2 launch crane_x7_rl reach_demo.launch.py policy_path:=$PWD/mujoco/policies/reach_v1.npz use_sim_time:=false
```

安全のために:
- 最初は MoveIt のサンプル（`example:=pose_groupstate`）で、実機が普通に動くことを確かめてから方策を動かす
- 周りに物や人がいない状態で、すぐに電源を切れるようにしておく
- 方策は「全関節 0（直立）→ 前方の目標へ」を繰り返す。目標は base_link から x 0.15〜0.40 m、y ±0.25 m、z 0.05〜0.45 m の範囲に出る
- 関節の速度は最大 1 rad/s。学習はシミュレーションだけなので、実機特有の遅れや振動が出たらすぐ止める

観測・行動の定義を変えるときは、`envs/crane_x7_reach.py` と `crane_x7_rl/policy.py` の `build_observation` を両方直してください。
関節名・制御周期・手先オフセットなどの設定値は `policy.npz` に一緒に保存され、ノードはそれを読みます。

## モデルを見る

```bash
.venv/bin/python -m mujoco.viewer --mjcf=mujoco/models/crane_x7/scene.xml
```

右側の Control パネルのスライダーで各関節を動かせます。
VS Code のターミナルから開いてウィンドウが出ない・落ちる場合は、ルートの README の「トラブルシューティング」を参照してください。

## モデルの中身

- 関節・リンク・メッシュ・関節の可動範囲は URDF と同じ（関節名も同じなので、ROS 側とそのまま対応が取れる）
- アクチュエータは 8 個、すべて位置制御: アーム 7 軸（`kp=100`）+ グリッパー `crane_x7_gripper_finger_a_joint`（`kp=20`）
  - `ctrl` に目標角度 [rad] を入れると、その角度に向かって動く（ROS の `joint_trajectory_controller` と同じ考え方）
  - 力の上限は URDF の `effort`（肩 2 軸は 10 N·m、それ以外 4 N·m）
- `finger_b` は `finger_a` に連動する（URDF の mimic を等式拘束に変換）
- visual メッシュは見た目だけ（group 2）、collision メッシュは当たり判定だけ（group 3、ビューアでは非表示）
- タイムステップ 2ms。実時間の約 370 倍の速さでシミュレーションできる（CPU 1 コア）

## モデルを作り直す

crane_x7_description の URDF を変えたときや、ゲインなどを調整したいときは、`tools/urdf_to_mjcf.py` の定数を変えて再生成します。

```bash
source /opt/ros/lyrical/setup.bash
source ros2_ws/install/setup.bash
.venv/bin/python mujoco/tools/urdf_to_mjcf.py
```
