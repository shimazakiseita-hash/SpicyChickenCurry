# MuJoCo（学習用シミュレーション）

MuJoCo ではミニボッチャの作戦と CRANE-X7 の到達動作を学習できます。ボッチャは [作戦の学習](#ミニボッチャの作戦どこに投げるか) から始めます。

```
mujoco/
├── models/crane_x7/
│   ├── crane_x7.xml   # ロボット本体（urdf_to_mjcf.py で自動生成。手で編集しない）
│   └── scene.xml      # 床・照明・目標表示つきのシーン（これを読み込む）
├── envs/
│   └── crane_x7_reach.py  # 到達タスクの Gymnasium 環境
├── train_reach.py     # 到達タスクを PPO で学習
├── export_policy.py   # 学習結果を ROS ノード用の policy.npz に書き出す
├── eval_reach.py      # policy.npz を MuJoCo で評価・表示
├── policies/          # チームで共有する学習済み方策
│   └── reach_v1.npz
├── runs/              # 学習結果の出力先（git 管理外）
└── tools/
    └── urdf_to_mjcf.py  # crane_x7_description の xacro → MJCF 変換
```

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

### 結果 (2026-12-14)

条件: 床のコート、6 球ずつ、投げ方 3 種類 (上投げ・下投げ・サイドスロー、投げのモデルは Gazebo の測定 `docs/data/sim_desk_*_20261207.csv` から)、
`--opponent mixed`、50 万球、6 環境、seed 0・1・2 の 3 本。評価は `eval_strategy.py --games 200 --seed 1000`。
比べる「ルールの作戦」は、ルールで狙う位置を決めて上投げだけで投げるもの。数字は 3 本の学習の平均 (勝率は最小〜最大)。

| 相手 | ロボットの順番 | ルールの作戦 (得点 / 勝率) | 学習した作戦 (得点 / 勝率) |
|---|---|---|---|
| heuristic | 先攻 | +0.81 / 90% | +0.98 / 97〜98% |
| heuristic | 後攻 | −0.64 / 20% | −0.32 / 32〜38% |
| jack | 先攻 | +1.04 / 100% | +2.18 / 100% |
| jack | 後攻 | −0.46 / 27% | −0.07 / 39〜46% |
| random | 先攻 | +0.90 / 94% | +1.23 / 100% |
| random | 後攻 | −0.17 / 40% | +0.24 / 59〜62% |

- 6 つの条件のすべてで、学習した作戦が、ルールの作戦より得点・勝率とも上でした。
- **後攻は、まだ弱い**です。勝率が 50% を超えたのは、相手がでたらめに投げる (random) ときだけでした。
- 投げのモデルは Gazebo の測定です。実機で測り直したら、値を入れ替えて学習し直します (`envs/boccia_strategy.py` の `ROBOT_THROWS`)。
- ROS の試合で使うには、`export_strategy.py` で書き出した `policies/strategy_v1.npz` を `match_node` の `strategy:=learned` で読みます。
  今の `strategy_v1.npz` は、この表の seed 0 (`strategy_20261214_135446`) です。

旧環境 (3 球、机の上のコート) での評価は [過去の測定と学習結果](../docs/results.md) に残しています。

下のセットアップを済ませ、リポジトリのルートで実行します。`mixed` は試合ごとに相手モデルを変えます。

```bash
.venv/bin/python mujoco/train_strategy.py --opponent mixed
```

ログに表示された run のフォルダを使って評価し、ROS 用の方策を書き出します。下の `YYYYMMDD_HHMMSS` は実際の日時に置き換えます。

```bash
run_dir=mujoco/runs/strategy_YYYYMMDD_HHMMSS
.venv/bin/python mujoco/eval_strategy.py "$run_dir"
.venv/bin/python mujoco/export_strategy.py "$run_dir"
```

評価では相手と先攻・後攻ごとの平均得点と勝率が出ます。書き出した `policy.npz` は [ROS で学習した作戦を使う手順](../ros2_ws/src/boccia/README.md#学習した作戦を使う) で使えます。

## セットアップ

リポジトリのルートで実行します。`python3-venv` が必要です（`sudo apt install python3-venv`）。

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
```

`--system-site-packages` を付けるのは、同じ Python から ROS の `rclpy` なども使えるようにするためです。
PyTorch は CPU 版です。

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
