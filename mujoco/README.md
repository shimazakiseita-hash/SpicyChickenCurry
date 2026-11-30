# MuJoCo（学習用シミュレーション）

MuJoCo で CRANE-X7 の動作を学習し、学習した方策を Gazebo（ROS 2）で動かす、という流れで使う予定です。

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

ボールの位置を見て「次にどこへ投げるか」を学習します。ロボット（赤 3 球）vs 人のモデル（青 3 球）の 1 エンドを、MuJoCo で何回も試合させます。

**MuJoCo で計算するのは、台とボールだけ**です（アームは入れない）。投げは「狙った位置に止まるように、手前に落として転がす」と考え、狙いにばらつきを足します。ボールどうしの当たりと転がりは MuJoCo が計算します。

| 項目 | 内容（`envs/boccia_strategy.py`） |
|---|---|
| 1 ステップ | ロボットの 1 球。人の番は、環境の中で人のモデルが投げる |
| ルール | ROS の `boccia_game/match.py` と同じ（ジャックから遠い側が次。片方が投げ終わったら、もう片方が残りを投げる） |
| 行動 | ジャックから見た向き・距離（0〜15 cm）の 2 次元。距離 0 ならジャックに当てにいく |
| 観測 | ジャックの位置、残りの数、両チームのコート上のボール（ジャックから近い順に 3 個、ジャックからの相対位置） |
| 報酬 | 試合が終わったときに、勝てば +得点、負ければ −得点。途中は「相手より近づいた分」を少しだけ |
| 投げのばらつき | ロボット: 1 cm 弱 + 3 回に 1 回は 4.5 cm 手前（Gazebo の 75 mm の結果から）。人: 3 cm |
| 人のモデル | 今のロボットの作戦（ジャックの手前 8.5 cm）と同じ選び方で投げる |
| 寸法 | ROS と同じ `court.yaml` を読む |

物理で合わせたこと:

- 転がり抵抗（`rolling_friction` 0.01）は、Gazebo と同じく約 0.5 m/s で 6 cm 転がって止まるように選んだ。
- 摩擦は `cone="elliptic"` にした。初期設定（pyramidal）だと、斜めに転がしたボールが横に曲がり、狙いが 2 cm ずれた（elliptic で 0.01 cm）。

```bash
.venv/bin/python mujoco/eval_strategy.py                                # 今の作戦とランダムを比べる
.venv/bin/python mujoco/train_strategy.py                               # 学習（既定 50 万球）
.venv/bin/python mujoco/eval_strategy.py mujoco/runs/strategy_<日時>   # 学習した作戦も比べる
```

今の作戦（ジャックの手前 8.5 cm、ふさがっていれば回る）とランダムの結果（300 試合、2026-11-30）:

| 作戦 | 平均得点 | 勝ち | 負け |
|---|---|---|---|
| 今の作戦 | +0.80 | 82% | 18% |
| ランダム（ジャックから 15 cm 以内） | +0.67 | 60% | 32% |

学習した作戦の結果（100 万球、並列 16、約 19 分、`runs/strategy_20261130_125409`、500 試合、2026-11-30）:

| 作戦 | 平均得点 | 勝ち | 負け |
|---|---|---|---|
| 学習した作戦 | +2.75 | 98.8% | 1.0% |
| 今の作戦 | +0.81 | 81.6% | 18.4% |
| ランダム | +0.63 | 61.8% | 31.4% |

**ただし、これは人のモデルの弱点を突いた結果で、本物の人に強いとは言えない。**

- 学習した作戦は、1 球目でジャックそのものを狙って当て、2・3 球目はジャックの真横（約 8 cm）に置く。止まった位置のジャックからの距離（約 8 cm）は、今の作戦（8.6 cm）とほとんど変わらない。
- 人のモデルは決まった選び方（ジャックの手前 8.5 cm、ふさがっていれば回る、駄目なら 12.75 cm の円）をするので、その場所や転がる道筋を先にふさぐと、人のモデルが遠くに追いやられる。それで 3 点取れている。
- 直すには、人のモデルにいろいろな選び方を混ぜる、自分どうしで対戦させる（self-play）、投げのばらつきを実機の値にする、など。
- ジャックに当てたあとの動き（柔らかいボール）が実機と合っているかも、まだ確かめていない。

まだやっていないこと: 学習した作戦を ROS（`match_node`）で使えるように書き出す。投げのばらつきを実機の値にする（実機で測ってから）。

## セットアップ

リポジトリのルートで実行します。`python3-venv` が必要です（`sudo apt install python3-venv`）。

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
```

`--system-site-packages` を付けるのは、同じ Python から ROS の `rclpy` なども使えるようにするためです。
PyTorch は CPU 版です（このチームの PC には NVIDIA GPU が無いため）。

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
