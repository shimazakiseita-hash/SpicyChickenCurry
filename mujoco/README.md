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

ボールの位置を見て「次にどこへ投げるか」を学習します。ロボット（赤 3 球）と相手モデル（青 3 球）の 1 エンドを繰り返します。MuJoCo では台とボールをモデル化し、投球は狙いの手前にボールを置いて転がします。コートの寸法は ROS と同じ `court.yaml` から読みます。

### T5 で直した環境

- 投球の開始位置がほかの球と重なる場合は、投球線に沿って手前へずらし、同じ停止位置を狙うよう初速を調整します。開始位置はコートの手前端までとし、そこでも重なる場合は場外の球として扱います。
- ジャックが場外に出た時点で試合を終了し、得点 0（勝敗なし）にします。次に投げる側は ROS の `match.py` と同じルールで決めます。ジャックから遠い側が投げ、最も近い球どうしの距離の差が `tie_tolerance`（既定 0.015 m）以下なら同距離として直前に投げた側がもう一度投げます。両側ともコート内に球がなければ交互に投げます。片方が投げ終われば、もう片方が残りを投げます。
- `reset(seed)` から 3 つの乱数生成器を作り、ロボットの投球、相手の投球、ジャックの位置に分けます。
- 相手は `opponent` で選べます。`heuristic` は今の作戦（ジャックの手前 8.5 cm を狙い、ふさがっていれば別の位置を選ぶ）、`jack` は常にジャックの真ん前、`random` はジャックを中心に各軸 ±10 cm の範囲を狙います。`mixed` は試合ごとにこの 3 種類から選び、相手の投球のばらつき（標準偏差 2〜5 cm）も変えます。
- `robot_first` は `True` でロボットが先攻、`False` で後攻、`None` で試合ごとにランダムです。学習では `None` を使います。
- 報酬は最後の得点だけです（勝てば正、負ければ負、引き分けは 0）。途中の距離差の変化を報酬に加える `shaping` は今回の学習では無効です。
- 観測は 23 次元です。ジャックの位置、両チームの残り球数、コート内の球の情報（各チーム最大 3 球、ジャックに近い順）に、ロボットが先攻かどうかを加えました。行動はジャックから見た向きと距離（0〜15 cm）の 2 次元で、1 ステップはロボットの 1 球です。

### 学習と評価

各 run の `config.json` に記録された学習条件は、100 万球、並列 6 環境、相手 `mixed`、`shaping=false` です。

| 学習 seed | run |
|---|---|
| 0 | `mujoco/runs/strategy_20261130_134101` |
| 1 | `mujoco/runs/strategy_20261130_134103` |
| 2 | `mujoco/runs/strategy_20261130_134105` |

評価は相手とロボットの先攻・後攻の組み合わせごとに、各作戦を 300 試合ずつ実行しました。各セルは「平均得点 / 勝率」で、学習した作戦の括弧内は 3 seed の最小〜最大です。今の作戦とランダムは 3 回の評価で同じ値だったため、平均と最小・最大が一致します。平均は評価出力の表示値から計算しています。ランダムの作戦はジャックから見た向きと距離（0〜15 cm）をランダムに選びます。

| 相手 | ロボットの順番 | 今の作戦 | ランダム | 学習した作戦 |
|---|---|---|---|---|
| `heuristic` | 先攻 | +0.86 / 86.0% | +0.34 / 65.0% | +1.46 (+1.39〜+1.54) / 99.3% (99.3〜99.3%) |
| `heuristic` | 後攻 | −0.45 / 27.0% | −0.87 / 22.0% | −0.07 (−0.26〜+0.05) / 45.1% (39.7〜49.3%) |
| `jack` | 先攻 | +2.08 / 93.0% | +0.44 / 66.7% | +1.80 (+1.61〜+1.93) / 100.0% (100.0〜100.0%) |
| `jack` | 後攻 | −0.43 / 23.3% | −0.64 / 18.0% | −0.15 (−0.22〜−0.07) / 36.8% (32.7〜40.3%) |
| `random` | 先攻 | +1.02 / 78.7% | +0.19 / 59.0% | +1.45 (+1.39〜+1.50) / 98.2% (97.3〜99.3%) |
| `random` | 後攻 | −0.18 / 42.7% | −0.01 / 51.0% | +0.69 (+0.51〜+0.82) / 71.6% (67.7〜73.7%) |

- 今の作戦は 3 種類すべての相手に対し、先攻では平均得点が正で勝率 78.7〜93.0%、後攻では平均得点が負で勝率 23.3〜42.7% でした。
- 学習した作戦は、先攻では全相手に 3 seed とも勝率 97.3% 以上でした。先攻の `jack` 戦では勝率 100.0% で、平均得点は今の作戦の +2.08 に対して +1.80 でした。
- 後攻で 3 seed とも勝率が 50% を超えた相手は `random` で、平均得点も全 seed で正でした。`jack` には全 seed で平均得点が負でした。`heuristic` には平均得点が正の seed が 2 つあり、勝率は全 seed で 50% 未満でした。後攻では 3 種類すべての相手に対し、学習した作戦の平均得点と勝率が今の作戦・ランダムの両方を上回りました。

前の結果（+2.75 / 98.8%）は直す前の環境（重なりの不具合あり）の結果で、使いません。

リポジトリのルートで実行します。

```bash
for seed in 0 1 2; do
  .venv/bin/python mujoco/train_strategy.py --steps 1000000 --envs 6 --seed "$seed" --opponent mixed
done

for run in mujoco/runs/strategy_20261130_13410{1,3,5}; do
  .venv/bin/python mujoco/eval_strategy.py "$run" --games 300
done
```

別の学習 run を評価する場合は、評価コマンドにその run のフォルダを指定します。フォルダを省略すると今の作戦とランダムを比較できます。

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
