# ミニボッチャ（boccia パッケージ群）

CRANE-X7 に卓上のミニボッチャをプレイさせるための ROS 2 パッケージ群です。
設計製作論実習３の SpicyChickenCurry チームが作りました。

## 何を作るのか

| 段階 | 内容 | 状況 |
|---|---|---|
| **段階 1** | コート上方の固定カメラでボール（ジャック 1 個 + 自分のボール数個）を見つけ、アームでつかんで指定した位置に置く・押し出す | ひな形まで作成済み（中身は TODO） |
| 段階 2 | 投球の力加減・角度を変えて、転がる距離や方向を制御する。ジャックにどれだけ近づけたかを数値化する | 未着手 |
| 段階 3 | MuJoCo + 強化学習で投球パラメータをシミュレーション上で最適化する | 未着手（`mujoco/` に到達タスクの学習の仕組みあり） |

## 全体の流れ（段階 1）

```
 RealSense D435 (コート上方に固定)            ← 実機が無いときは boccia_sim が代わりに画像を出す
   │ カラー画像 / 深度画像 / カメラ情報
   ▼
 ball_detector (boccia_perception)          ← 色でボールを探し、深度から 3 次元位置を求める
   │ /boccia/balls  (BallArray, base_link 座標)
   ├──────────────► scorer (boccia_game)    → /boccia/score (ジャックとの距離)
   ▼
 game_manager (boccia_game)                 ← どのボールをどこへ動かすか決める
   │ /boccia/move_ball  (MoveBall アクション)
   ▼
 move_ball_server (boccia_manipulation)     ← MoveIt で「つかむ → 運ぶ → 置く/押す」
   │
   ▼
 CRANE-X7 (実機 / 仮想モーター / Gazebo)   ← crane_x7_ros の launch で別に起動する
```

## パッケージ

| パッケージ | 言語 | 役割 | 主なファイル |
|---|---|---|---|
| `boccia_interfaces` | (定義のみ) | メッセージ・アクションの定義 | `msg/Ball.msg`, `msg/BallArray.msg`, `msg/Score.msg`, `action/MoveBall.action` |
| `boccia_perception` | Python | ボール検出 | `ball_detector_node.py`, `detection.py`（ROS に依存しない画像処理）, `config/ball_detector.yaml` |
| `boccia_manipulation` | Python | アーム動作（MoveIt） | `move_ball_server.py`, `config/move_ball.yaml`, `config/moveit_py.yaml` |
| `boccia_game` | Python | 試合の進行と得点計算 | `game_manager_node.py`, `scorer_node.py` |
| `boccia_sim` | Python | 実機なしで試すためのダミーデータ | `fake_ball_publisher.py`（L0）, `synthetic_camera_node.py`（L1）, `config/scenario_default.yaml`, `world.py`（L2） |
| `boccia_bringup` | Python | 起動ファイルと共通設定 | `launch/*.launch.py`, `config/court.yaml`, `config/camera_extrinsics.yaml` |

担当を分けるときの目安: 認識（perception）、アーム（manipulation）、試合・学習（game と `mujoco/`）、ハード・シミュレーション（sim、コートやボールの製作、カメラの取り付け）。

## トピック・アクション・座標系

| 名前 | 種類 | 型 | 内容 |
|---|---|---|---|
| `/camera/color/image_raw` | トピック | `sensor_msgs/Image` | カラー画像（RealSense または合成） |
| `/camera/aligned_depth_to_color/image_raw` | トピック | `sensor_msgs/Image` | カラーに位置合わせした深度（16bit, mm） |
| `/camera/color/camera_info` | トピック | `sensor_msgs/CameraInfo` | カメラの内部パラメータ |
| `/boccia/balls` | トピック | `boccia_interfaces/BallArray` | 検出したボール（`base_link` 座標） |
| `/boccia/score` | トピック | `boccia_interfaces/Score` | ジャックと各ボールの距離 |
| `/boccia/move_ball` | アクション | `boccia_interfaces/action/MoveBall` | ボールを 1 個つかんで置く・押し出す |
| `/boccia/play_once` | サービス | `std_srvs/Trigger` | 「次の 1 球」を動かす（段階 1） |

座標系（TF）:

- `base_link`: CRANE-X7 の根元。x がロボットの正面、y が左、z が上。**ボールの位置は全部この座標で扱う。**
- `camera_link`: RealSense 本体。`base_link → camera_link` は `config/camera_extrinsics.yaml` の値を `camera_tf.launch.py` が流す。
- `camera_color_optical_frame` など: `camera_link` から先は realsense2_camera が流す。

ボールの種類は色で表します（`Ball.TYPE_JACK` / `TYPE_RED` / `TYPE_BLUE`）。どちらの色が自分のチームかは `court.yaml` の `team_color` で決めます。

## 設定ファイル

| ファイル | 中身 | 使うもの |
|---|---|---|
| `boccia_bringup/config/court.yaml` | コートの位置・大きさ、ボールの直径、自分の色 | game, sim（将来は MuJoCo の学習環境からも読む） |
| `boccia_bringup/config/camera_extrinsics.yaml` | 固定カメラの取り付け位置（`calibrate_camera` で求める） | `camera_tf.launch.py` |
| `boccia_bringup/config/calibration_marker.yaml` | カメラの位置合わせに使う AR マーカーの種類・大きさ・置く位置 | `calibrate_camera`, `make_marker` |
| `boccia_perception/config/ball_detector.yaml` | 色の範囲（HSV）、トピック名 | ball_detector |
| `boccia_manipulation/config/move_ball.yaml` | つかむ高さ、グリッパーの開閉角、速度（Gazebo の値） | move_ball_server |
| `boccia_manipulation/config/move_ball_real.yaml` | 実機で上書きする値（`real:=true`、`real.launch.py` は自動で付ける） | move_ball_server |
| `boccia_sim/config/scenario_default.yaml` | ダミーデータのボール配置（正解の位置） | fake_ball_publisher, synthetic_camera |

数値はすべて仮の値です。コートやカメラを実際に作ったら測って書き換えてください。

## 動かし方

ビルド（リポジトリの README のセットアップが済んでいる前提）:

```bash
cd ros2_ws
colcon build --symlink-install
source install/setup.bash
```

ロボット側（アームを動かすとき）は、どれか 1 つを別のターミナルで起動しておきます。

```bash
ros2 launch crane_x7_examples demo.launch.py use_mock_components:=true   # 仮想モーター（実機なし）
ros2 launch crane_x7_examples demo.launch.py port_name:=/dev/ttyUSB0     # 実機
```

実機で動かすときは、先に [実機の手順](../../../docs/real_robot.md) を読んでください（安全の注意、準備、75 mm のボールを持てるかの確認）。

### 実機が無いときのダミーデータ（L0 → L1 → L2 の順に作る）

| レベル | 起動 | 何が偽物か | 何を確かめられるか |
|---|---|---|---|
| **L0** | `ros2 launch boccia_bringup dummy_l0.launch.py` | 検出結果そのもの（シナリオのボール位置をそのまま出す） | 試合進行とアーム動作 |
| **L1** | `ros2 launch boccia_bringup dummy_l1.launch.py` | カメラ画像（シナリオの位置にボールがある画像と深度を合成） | 検出・座標変換も含めた全体。正解が分かるので検出の誤差も測れる |
| L2 | `ros2 launch boccia_bringup gazebo.launch.py camera:=true` | 物理シミュレーション（コート・ボール・カメラ） | つかむ・転がるところまで含めた全体 |
| 実機 | `ros2 launch boccia_bringup real.launch.py` | なし | 本番 |

検出だけを試したいときは `with_arm:=false` を付けるとアーム動作のノードを起動しません。

1 球動かす（試合進行 `game_manager`）:

```bash
ros2 param set /game_manager target_x 0.35     # 目標 (base_link 座標 [m])
ros2 param set /game_manager target_y -0.05
ros2 param set /game_manager mode place        # place: 置く / push: 押し出す
ros2 service call /boccia/play_once std_srvs/srv/Trigger
ros2 topic echo /boccia/score                  # ジャックとの距離
ros2 service call /boccia/reset std_srvs/srv/Trigger   # 「どのボールを動かしたか」の記録を消す
```

`game_manager` の決まりごと:

- 自分の色のボールのうち、目標の近く（`done_radius` 3 cm 以内）にあるものと、前に拾った位置にあるものを除き、**ロボットに一番近いもの**を選ぶ。
- 他のボールの位置を MoveBall の依頼に入れて渡す。アーム側は MoveIt でそれらを避ける（下の「アーム動作の作り」）。
- 置く場所の **9 cm 以内（`place_clearance`）**、押し出す道筋の **9.5 cm 以内（`push_clearance`）** に他のボール（ジャックも含む）があると断る（直径 75 mm のボールのとき）。
  - 「ボールの直径 + 手の中でのボールの位置のずれ（Gazebo で ±1.5 cm ほど）」から決めた（直径 43 mm のときは 6 cm）。5 cm で置いたときに、運んでいるボールがジャックに当たったことがある。ボッチャの得点のルールとは関係ない。
  - これより近くに寄せるのは、段階 2 の「転がして寄せる」で行う予定。
- アームの動作には 15 秒ほどかかる。サービスは依頼を出したところで返事をし、結果はログに出る。動作中の依頼は断る。

### Gazebo で試す（ボール選び → アーム動作 → 得点）

台とコートのワールドにシナリオのボールを置き、試合進行・得点計算・アーム動作まで起動します（L2）。
ボールの位置の出し方は 2 通りあります。

- **`camera:=false`（初期値）**: `gazebo_ball_publisher` が Gazebo の中のボールの本当の位置を `/boccia/balls` に出す。カメラの描画が無いぶん軽い。
- **`camera:=true`**: Gazebo の中の固定カメラ（RGB-D）の画像を、RealSense と同じトピック名で流し、`ball_detector` が `/boccia/balls` を出す。実機と同じ流れ。本当の位置は `/boccia/balls_truth` に出るので、検出の誤差が分かる。

ワールドは起動のたびに `court.yaml`（コート）と `camera_extrinsics.yaml`（カメラの位置）から作る（`boccia_sim/world.py`）。設定を変えても Gazebo の中と食い違わない。

```bash
# ターミナル1: Gazebo + MoveIt + ボール + 試合進行・得点・アーム (15 秒ほど待ってからボールが出る)
ros2 launch boccia_bringup gazebo.launch.py
ros2 launch boccia_bringup gazebo.launch.py camera:=true   # カメラで検出する場合

# ターミナル2: 上の「1 球動かす」と同じ手順で play_once を呼ぶ

# アームだけを直接動かすこともできる: 赤ボール (0.22, 0.00) を (0.35, -0.05) に置く
ros2 action send_goal /boccia/move_ball boccia_interfaces/action/MoveBall \
  "{ball: {type: 2, position: {x: 0.22, y: 0.0, z: 0.030}}, target: {x: 0.35, y: -0.05}, target_frame: base_link, mode: 0}" --feedback
# mode: 1 にすると、目標の 5 cm 手前に置いてから押し出す

# ボールの位置を確かめる / ボールを最初の配置に戻す
gz model -m boccia_ball_3_red -p
ros2 run boccia_sim gazebo_ball_spawner --ros-args \
  -p scenario:=$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_default.yaml \
  -p court_config:=$(ros2 pkg prefix boccia_bringup)/share/boccia_bringup/config/court.yaml
```

アーム動作の作り（`boccia_manipulation/move_ball_server.py`）:

- **長い移動**（ボールの上へ、運ぶ、home へ）は OMPL で計画する。MoveIt はボールの位置を知らないので、このときだけコートの上の高さ 6 cm までを「立ち入り禁止の箱」にして、ボールの上を高く通らせる。
- **短い移動**（上下、押し出し）は、今の関節角から少しずつ逆運動学を解き（減衰最小二乗法）、Pilz PTP で各関節をまっすぐ動かす。手先が真下を向く姿勢は特異姿勢に近く、普通の逆運動学や Pilz LIN では関節角が大きく飛んで失敗するため。
- 置くときはボールを台に 2 mm 押し付けてから、グリッパーをゆっくり開く（2 本の指が同時に離れず、ボールを横に弾いてしまうため）。
- **他のボールを避ける**: MoveBall の `obstacles`（他のボール）を MoveIt に球の障害物として教える。動かすボールは、つかむまでは障害物、つかんだあとは「手に付いた物」として扱うので、運ぶ途中のボールも他のボールに当たらない経路になる。
- **手首の向き**: 指が開く向きを、近くのボールの向きと直角にする。
- **動き出す前の確認**: つかむ・置く・押すときの手（指を開いた状態と握った状態の両方）が何にも当たらない手首の向きを、15° 刻みで探す。見つからなければ、ボールに触る前に中止する（途中で止まってボールを持ったままになるのを防ぐ）。

試合進行を通した結果（`play_once` を 3 回、2026-10-05）: 置く 1.0 cm / 2.8 cm、押す 1.7 cm。
このとき 3 球目の押し出しが、1 球目のボールを手で弾いてしまったため、他のボールを避ける仕組みと上の確認を入れた。

他のボールを避ける仕組みを入れたあとの結果（2026-10-05）:

| 置いた場所 | 結果 |
|---|---|
| ジャックから 5.5 cm | 成功（目標との誤差 1.2 cm、ジャックは動かず） |
| ジャックから 5 cm・別の赤ボールから 6.7 cm | 動き出す前の確認で中止（指の入る向きが無い）。ボールは動かさずに済んだ |
| ジャックから 5 cm（反対側） | 動作は完了したが、運んでいたボールがジャックに当たり 2.7 cm 動かした → `place_clearance` を 6 cm にした |

Gazebo での結果（2026-10-05 時点）:

| モード | 目標との誤差 | 備考 |
|---|---|---|
| 置く（place） | 1.2〜1.6 cm | つかんだときの位置が毎回 ±1.5 cm ほどずれる（指の面に沿ってボールが動く） |
| 押す（push） | 1.7 cm | 押す速さは `push_velocity_scaling`（段階 2 の「力加減」につながる） |

Gazebo で分かっている制限:

- **ボールに転がり抵抗が無い。** そのままだと少し触れただけで止まらずに転がり続けるので、`gazebo_ball_spawner` が Hydrodynamics プラグインで回転の速さに比例する抵抗をかけている（本物の転がり抵抗とは違う近似）。強さは `rolling_decay`（転がる速さが 1 秒あたりどれだけの割合で減るか、初期値 8 /s）で、重さ・大きさが変わっても止まり方が同じになるようにしている。転がる距離は実物で測って合わせる。
- **finger_b はソフトウェアで finger_a に合わせて動かしている**（物理エンジンが mimic に対応していない）ため、開閉のタイミングが少しずれる。
- **カメラ付き（`camera:=true`）で、MoveIt が「Action client not connected」で動かないとき**: 起動中にカメラの画像が流れると、ノードどうしが互いを見つける通信が取りこぼされることがある。今はカメラの画像を、ほかのノードの起動から 15 秒遅らせて流している。それでも起きるときは、起動し直す。
- **プロセスを `kill -9` で止めていると、Fast DDS の共有メモリ（`/dev/shm`）に残りがたまり、通信がおかしくなることがある。** そのときは `fastdds shm clean`（使われていないものだけを消す）。
- **Gazebo をもう一度起動する前に、前の Gazebo が残っていないか確認する。** `gz-sim-main` が残っていると、コントローラの起動に失敗する（`Controller already loaded`）。`pkill -f gz-sim` で止める。

RealSense の実機が届いたら、rosbag2 で録画しておくと、ロボットなしで何度でも検出を試せます。

```bash
ros2 bag record /camera/color/image_raw /camera/aligned_depth_to_color/image_raw /camera/color/camera_info /tf_static
```

## カメラでボールを見つける（boccia_perception）

固定カメラ（RealSense D435）のカラー画像と深度画像から、ボールの 3 次元位置を出す。

1. **色でボールの候補を探す**（`detection.find_blobs`）: HSV の範囲（`ball_detector.yaml`）でジャック（白）・赤・青の領域を取り出し、円に近い領域をボールとする。
   - 同じ色のボールがくっついて 1 つの領域になったときは、距離変換（各画素から領域の外までの距離）の山を数えて分ける。
2. **深度を測る**（`surface_depth`）: ボールの中心付近の深度の中央値（ボールの表面までの距離）。
3. **中心の位置を出す**（`ball_center`）: 中心の画素を通る視線に沿って、表面からさらに半径（`court.yaml` の直径の半分）だけ奥の点。
4. **base_link 座標に変換する**: TF（`base_link → camera_link` は `camera_extrinsics.yaml`、その先は RealSense が出す）。

```bash
# 合成カメラ画像（L1）で、検出だけを動かす
ros2 launch boccia_bringup dummy_l1.launch.py with_arm:=false
ros2 topic echo /boccia/balls
```

合成画像での結果（2026-10-26）:

| 条件 | 見逃し | 正解との誤差 |
|---|---|---|
| ボールが離れている（ノイズなし） | 0 | 平均 0.7 mm・最大 0.9 mm |
| 深度ノイズ 2 mm・色ノイズ 3（RealSense 相当） | 0 | 平均 1.3 mm・最大 1.9 mm |
| 同じ色のボールがくっついている | 0 / 40 | 平均 1.1 mm・最大 1.6 mm |
| ROS で動かしたとき（L1、10 Hz） | 0 | 平均 1.2 mm・最大 1.9 mm |

Gazebo のカメラ画像（`gazebo.launch.py camera:=true`、影あり、2026-10-26）: 赤ボールは 1 mm 以内。ジャックは 3〜5 mm（影になった側が白の範囲から外れて、中心が光の来る側にずれる）。
はじめはロボットの根元の赤い部品を赤ボールと間違えたので、ボールの中心の高さが台の上のボールの高さ（台の面 + 半径）から 3 cm 以上ずれるものは捨てるようにした（`max_height_error`）。手に持って持ち上げたボールも、これで除かれる。

合成画像・Gazebo は理想的なので、実物では次のことが効いてくる（未確認）:

- **照明・影・反射**: 色の範囲（HSV）は実物の画像を見て調整する。白いジャックは、明るい台や反射と区別しにくい。
- **カメラの位置合わせ**: `camera_extrinsics.yaml` は仮の値。ずれると、その分だけ全部のボールの位置がずれる（下の「カメラの位置合わせ」）。
- **アームが写る**: 合成画像にはアームを描いていない。アームがボールを隠すと見えなくなるので、検出はアームが home にいるときに使う。
- **深度の穴**: RealSense の深度は、ボールの縁や反射で 0（測れない）になることがある。中心付近の中央値を使っているので多少の穴には強い。

## 投げる（段階 2、ThrowBall）

アームを振って空中でボールを離す投げ方（C3）。上投げと下投げの 2 種類がある（ThrowBall の `style`）。

- **ボールはコートの外の「ボール置き場」**（`court.yaml` の `supply`）から取る。
- **上投げ（`style: 0`）**: 腕をまっすぐ上に伸ばし、肩の上下の関節（tilt）だけを後ろから前へ一定の速さで振る。高さ 0.6 m 付近で指を開くと、ボールが手から落ちるように離れる。アームはコートの中に入らない。
- **下投げ（`style: 1`）**: 肘を曲げて手を低くし、肩が前に倒れるのに合わせて肘を伸ばす（肩 1 rad あたり肘 2 rad）。手が下から前上へ振り上がり、高さ 0.25 m 付近で斜め上に離れる（山なり）。
  - 手がコートの手前側の上（ボールの約 9 cm 上）を通る。
  - ボールは指を開いても手のひらに乗ったまま（重力で押し付けられて）離れず、**手が減速し始めた瞬間に離れる**。そのため離す角度ちょうどで減速を始め、指はその 0.1 s 前に開いておく。離す瞬間が指ではなく腕の減速で決まるので、指のタイミングのずれに強い。
  - 振り方の値（肘の角度、手首の曲げなど）は、手のひらの向き・離す高さ・振りの最低点（台から 15 cm 以上）の条件で、順運動学を総当たりして決めた。
- 振る速さ・離す角度は、どちらも肩（tilt）の速さ・角度で指定する。向きは根元の旋回（`direction`）で決め、振っている間は変えない。
- **手首**: 前に 90° 曲げて指先を投げる向きに向け（手のひらがボールを後ろから押す）、さらに 90° 回して指が左右に開くようにする。
  - 指が上向きのままだと、ボールが手のひらに乗ったまま離れなかった。
  - 指が前後に開くと、前の指がボールの通り道をふさいだ。
- **離すタイミング**: 振りの軌道を、少し先の時刻から始まるようにしてコントローラに直接送り（MoveIt を通さない）、計算した時刻に指を開く指令を出す。
- **落ちる位置の予想**: 離す角度での手先（ボールの中心）の位置と、その角度での速度（位置を角度で微分 × 振る速さ）から、放物線で計算する（`throw_math.py`）。

```bash
# Gazebo を起動した状態で（gazebo.launch.py）
ros2 action send_goal /boccia/throw_ball boccia_interfaces/action/ThrowBall \
  "{ball: {type: 2, position: {x: 0.10, y: -0.30, z: 0.030}, diameter: 0.06}, direction: 0.0, swing_speed: 1.0, release_tilt: 0.0}" --feedback

# 条件を変えて何回も投げ、落ちた位置のばらつきを記録する（CSV と条件ごとのまとめ）
ros2 run boccia_sim throw_sweep --speeds 1.0 1.5 --release-tilts 0.15 0.0 --repeats 3
ros2 run boccia_sim throw_sweep --style underhand --speeds 0.6 0.8 1.0 --release-tilts 0.1 0.0 --repeats 3
ros2 run boccia_sim throw_sweep --speeds 1.0 --release-tilts 0.0 --repeats 1 --save-traj   # 軌跡も保存
```

上投げの Gazebo での結果（2026-10-11、各条件 3 回）:

| 振る速さ [rad/s] | 離す角度 [rad] | 落ちた位置の平均 x | ばらつき x / y | 予想とのずれ x / y |
|---|---|---|---|---|
| 1.0 | +0.15 | 0.18 m | 0.4 / 1.1 cm | −1.6 / −3.0 cm |
| 1.0 | 0.00 | 0.25 m | 0.6 / 1.5 cm | −1.5 / −2.5 cm |
| 1.5 | +0.15 | 0.26 m | 0.4 / 1.2 cm | −2.7 / −2.8 cm |
| 1.5 | 0.00 | 0.32 m | 0.7 / 1.3 cm | −2.3 / −2.6 cm |

下投げの Gazebo での結果（2026-10-26、各条件 3 回）:

| 肩の速さ [rad/s] | 離す角度 [rad] | 落ちた位置の平均 x | ばらつき x / y | 予想とのずれ x / y |
|---|---|---|---|---|
| 0.6 | +0.10 | 0.31 m | 1.0 / 0.8 cm | +3.1 / −1.2 cm |
| 0.6 | 0.00 | 0.36 m | 0.5 / 0.8 cm | +4.2 / −1.2 cm |
| 0.8 | +0.10 | 0.32 m | 1.0 / 1.1 cm | +2.4 / −2.0 cm |
| 0.8 | 0.00 | 0.38 m | 0.5 / 0.4 cm | +5.2 / −2.5 cm |
| 1.0 | 0.00 | 0.38 m | 0.5 / 1.3 cm | +3.2 / −1.1 cm |

- 肩 1.0 rad/s・離す角度 +0.10 は、振りかぶったときに肘が可動範囲を超えるので、動き出す前に断られる。
- 下投げは上投げと同じくらいのばらつき（1 cm 前後）で、狙える範囲は 0.31〜0.38 m と狭い（上投げは 0.18〜0.32 m）。
- 予想より毎回 2〜5 cm 遠くに落ちる。手が減速し始めてからボールが離れ切るまでの押し出しを、予想に入れていないため。向きが一定なので補正できる。

上投げについて:

- 指が開き始める角度のずれは ±0.006 rad 以下（タイミングにして数 ms）。
- 予想とのずれは毎回ほぼ同じ向き（少し手前・少し右）なので、補正できる。指が開き切るまでの時間（約 20 ms）と、2 本の指が開くタイミングのずれが原因と考えられる。
- Gazebo の結果なので、実機では離すタイミングの遅れやボールの柔らかさで変わる。実機で同じ試験をして合わせる必要がある。
- 上の表は 60 mm・90 g のボールのとき。75 mm・210 g のボールでの結果は「ボールの大きさについて」を参照。

## 狙って投げる（ThrowBall の aim）

「この位置に止めたい」から、投げ方（上投げ・下投げ）・振る速さ・離す角度・向きをサーバーが決める。
計算は `boccia_manipulation/targeting.py`、使う表は `boccia_manipulation/config/throw_table.yaml`。

**考え方**: 物理の計算（放物線）ではなく、**実際に投げて測った表**を使う。

- 投げる向き（根元の旋回）を変えても、腕全体が根元の軸のまわりに回るだけなので、ボールの止まる位置も同じ角度だけ回る。
- そこで、向き 0 で投げたときに止まった位置（前への距離と横のずれ）を、投げ方・離す角度・速さごとに測って表にしておく。
- 目標までの距離に合う速さを、表の 2 つの速さの間を直線で補間して求める。横のずれの分だけ向きを回して打ち消す。
- 届く候補が複数あれば、ばらつきが一番小さいものを選ぶ。表の範囲の外（測っていない速さ）には投げない。
- 指が開く遅れや、落ちてから転がる分（Gazebo では前に 3〜8 cm）も、実測なので自然に表に入る。

```bash
# ThrowBall で直接狙う (style: 2 = 自動で選ぶ。0 / 1 なら上投げ / 下投げだけから選ぶ)
ros2 action send_goal /boccia/throw_ball boccia_interfaces/action/ThrowBall \
  "{ball: {type: 2, position: {x: 0.10, y: -0.30, z: 0.030}, diameter: 0.06}, aim: true, style: 2, target: {x: 0.35, y: 0.05}}" --feedback

# 試合進行から: ボール置き場の自分のボールを、ジャックの手前 8.5 cm (jack_standoff) を狙って投げる
ros2 launch boccia_bringup gazebo.launch.py scenario:=$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_throw.yaml
ros2 param set /game_manager mode throw
ros2 param set /game_manager throw_target jack      # param にすると target_x, target_y を狙う
ros2 service call /boccia/play_once std_srvs/srv/Trigger

# 狙いの精度を測る (目標を変えて何回も投げる)
ros2 run boccia_sim aim_test --targets 0.22,0.05 0.37,0.0 0.30,0.20 --repeats 2
```

**表の作り方**（ボールや `move_ball.yaml` の投げ方の設定を変えたら作り直す。`throw_sweep` と `aim_test` は Gazebo 専用なので、実機では [実機の手順](../../../docs/real_robot.md) のとおり手で測る）:

```bash
# 1. 条件を変えて、各 3 回ずつ投げる (Gazebo で上投げ 54 回 + 下投げ 36 回、合わせて 40 分ほど)
ros2 run boccia_sim throw_sweep --style overhand --speeds 0.8 1.0 1.25 1.5 1.75 2.0 \
  --release-tilts 0.15 0.0 -0.15 --repeats 3 --out over.csv
ros2 run boccia_sim throw_sweep --style underhand --speeds 0.5 0.6 0.7 0.8 0.9 1.0 \
  --release-tilts 0.1 0.0 --repeats 3 --out under.csv
# 2. 表にする (止まった位置で作る。--position landing で最初に落ちた位置)
ros2 run boccia_manipulation make_throw_table over.csv under.csv \
  --out src/boccia/boccia_manipulation/config/throw_table.yaml --note "Gazebo 2026-10-26"
```

サーバーは投げるたびに表を読み直すので、表を作り直したらビルドし直すだけでよい（サーバーの再起動は要らない。`--symlink-install` でビルドしていれば、ビルドし直しも要らない）。

Gazebo での結果（2026-10-26、60 mm・90 g のボール。75 mm・210 g は「ボールの大きさについて」）:

- 届く距離（止まった位置）: 上投げ 0.19〜0.51 m、下投げ 0.34〜0.43 m（根元から）。コートの一番奥（0.55 m）には届かない。
- 狙った位置と止まった位置のずれ: **平均 1.6 cm、最大 3.7 cm**（コートのあちこち 6 か所 × 2 回）。最初に落ちた位置で作った表なら、落ちた位置のずれは平均 1.1 cm だが、そのあと転がるので、止まる位置で作る方がよい。
- ジャックの手前 7 cm を狙って試合進行から投げると、目標から 0.5 cm の位置に止まり、ジャックには当たらなかった。
- 今の表では、ばらつきの値が小さい上投げばかりが選ばれる。ばらつきは 3 回分から計算しているだけなので、本当に上投げの方がよいかは、回数を増やして確かめる必要がある。

## ロボット vs 人の試合（match_node）と試合のウィンドウ（match_gui）

ボッチャのルールどおりに、ロボット（赤）と人（青）が交互に投げる 1 エンドを進めます（`boccia_game/match_node.py`、ルールの判断は `match.py`）。
**ルールと、困ったときの操作は [docs/match_rules.md](../../../docs/match_rules.md) にまとめてあります。**

ロボットの番では、見に行って（手首のカメラ）、今の作戦（`selection.choose_game_target`）で狙う位置を決めて投げます。人が投げたら、ウィンドウの「人が投げた」ボタン（または `/boccia/human_done`）で知らせます。

- ロボットの残りのボールは「`robot_balls` − 投げた数」で数える（カメラで置き場を数えると、見えなかっただけで減ってしまうため）
- うまくいかないとき（見えない、狙えない、投げられない、ジャックが場外）は試合を終わらせずに**一時停止**し、人が確かめてから「再開」か「投げたことにする」を選ぶ
- 「試合を中断」はアームの動作を取り消してから止める。取り消しが終わるまで次の試合は始められない。**非常停止ではない**
- move_ball_server は、MoveBall・ThrowBall・/boccia/look を同時に 1 つしか受け付けない（動作中の依頼は断る）

```bash
# 実機
ros2 launch boccia_bringup real.launch.py
ros2 launch boccia_bringup match_gui.launch.py            # 普通のターミナルで (VS Code の snap 版だと開かないことがある)

# Gazebo (図をクリックすると、人の代わりにそこへ青いボールが置かれる)
ros2 launch boccia_bringup gazebo.launch.py scenario:=$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_match.yaml
ros2 launch boccia_bringup match_gui.launch.py use_look:=false use_sim_time:=true
```

| サービス・トピック | 型 | 内容 |
|---|---|---|
| /boccia/start_match | std_srvs/Trigger | 試合を始める |
| /boccia/human_done | std_srvs/Trigger | 人が 1 球投げた |
| /boccia/match_resume | std_srvs/Trigger | 一時停止から再開（見に行ってから次を決める） |
| /boccia/match_count_throw | std_srvs/Trigger | 一時停止中に、直前のロボットの投球を 1 球と数えて再開 |
| /boccia/stop_match | std_srvs/Trigger | 試合を中断 |
| /boccia/match_state | std_msgs/String (JSON, latched) | 状態 (`phase`: idle / running / paused / stopping / finished)、手番、残り、暫定の勝ち・得点、一時停止の理由、狙いと理由 |
| /boccia/match_status | std_msgs/String (latched) | 状態の文章（ログと同じ） |
| /boccia/match_target | geometry_msgs/PointStamped (latched) | ロボットが狙う位置 |

ウィンドウ（`match_gui`、1240×680）: 左にコートを上から見た図（狙いはマゼンタ、落ちてから止まるまでの矢印、ボールの横にジャックまでの距離）、右に暫定の得点・手番・残りのボール・一時停止の理由・狙いの理由・ボタン・出来事の記録。ボタンは状態に合わせて押せる・押せないが変わり、「試合を中断」は確認が出ます。

Gazebo での確認（2026-11-30、`scenario_match.yaml`、人のボールはスクリプトで置いた）:
- 6 球（ロボット 3、人 3）をルールどおりに投げ、人の勝ち 3 点
- ロボットが投げている途中で中断 → `stopping` → アームの取り消しが終わってから `idle`。`stopping` の間の試合開始は断られた

## 1 試合を通して行う（play_game）

ボール置き場にある自分のボールを全部投げ終わるまで、「見る → 狙う位置を決める → 投げる → 止まるのを待つ」を自動でくり返し、最後にボッチャの得点を出す（`boccia_game/game_manager_node.py`）。

```bash
ros2 launch boccia_bringup gazebo.launch.py camera:=true \
  scenario:=$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_game.yaml
ros2 service call /boccia/play_game std_srvs/srv/Trigger    # 始める
ros2 service call /boccia/stop_game std_srvs/srv/Trigger    # 途中で止める (投げている 1 球は最後まで投げる)
```

- **まだ投げていないボール**: `court.yaml` の `supply_area`（ボール置き場の範囲）の中にある自分のボール。根元に近いものから投げる。
  「コートの外にあるもの」にしていたら、投げたあとコートの外に転がり出たボールをまた拾いに行って失敗したので、置き場の範囲をはっきり決めた。
- **狙う位置**（`selection.choose_game_target`）: ジャックのロボット側 8.5 cm（`jack_standoff`）。そこが他のボールから 8.5 cm 以内（`game_clearance`）でふさがっていれば、ジャックのまわりを ±30°、±60°… と回して、空いていて、コートの中で、投げて届く（`throw_min_reach`〜`throw_max_reach`）点を選ぶ。
- **得点**（`scoring.boccia_points`）: 相手の一番近いボールより、ジャックに近い自分のボールの数。
- 毎回、判断に使ったボールの位置（「見えているボール」）をログに出す。
- 2 回続けて投げられなかったら、試合を終える。

Gazebo での結果（60 mm・90 g のボール、カメラで検出、`scenario_game.yaml`: ジャックの手前を青がふさいでいる、赤 3 球、2026-10-26）:

| 球 | 狙った位置 | 止まった位置 | ずれ |
|---|---|---|---|
| 1 | ジャックの右前 (0.355, −0.023) | (0.365, −0.047) | 2.6 cm |
| 2 | ジャックの左前 (0.342, 0.098)（1 球目を避けた） | (0.335, 0.145) | 4.7 cm |
| 3 | ジャックの左 (0.412, 0.105) | (0.397, 0.101) | 1.5 cm（ジャックと 2 球目に当たり、ジャックが 2.9 cm 動いた） |

得点 1（赤の一番近いボール 7.3 cm、青 8.2 cm）。

分かっていること・今後:

- ジャックの近くに落とすと、まわりのボールやジャックに当たって動かすことがある。当てて動かす作戦（相手のボールをはじく、ジャックを寄せる）は、まだ入れていない。
- 投げる前の失敗（計画に失敗して home に戻れないなど）でアームがコートの上に止まると、カメラがアームの赤い部品をボールと間違えることがある。そのときは `gazebo.launch.py` を起動し直すか、アームを home に戻す。

## 実装状況（TODO）

ひな形の段階では、ノードは起動して決められたトピックやアクションをやり取りしますが、中身の処理はまだありません。
各ファイルの `TODO(段階1)` に、やることと手順を書いてあります。

- [x] `boccia_sim/fake_ball_publisher.py`: シナリオから `Ball` を作って出す（L0。テスト: `colcon test --packages-select boccia_sim`）
- [x] `boccia_game/scorer_node.py`: ジャックとの距離を計算する（計算は `scoring.py`。テスト: `colcon test --packages-select boccia_game`）
- [x] `boccia_game/game_manager_node.py`: 自分のボールを選んで MoveBall を依頼する。`mode: throw` ではボール置き場のボールを ThrowBall で狙って投げる（選び方は `selection.py`。Gazebo で確認済み）
- [x] `boccia_manipulation/move_ball_server.py`: MoveIt で「つかむ → 運ぶ → 置く/押す」（Gazebo で確認済み。実機は未確認）
- [x] `boccia_sim/synthetic_camera_node.py`: 合成画像を作る（L1。描画は `render.py`）
- [x] `boccia_perception/detection.py`, `ball_detector_node.py`: 色と深度でボールを検出する（合成画像で確認済み。実物の画像では未確認。テスト: `colcon test --packages-select boccia_perception`）
- [x] 1 試合を通して行う: `game_manager_node.py` の `play_game`（Gazebo・カメラで確認済み。上記）
- [x] 狙って投げる: `targeting.py`, `make_throw_table.py`, `aim_test.py`（Gazebo で確認済み。実機では表の作り直しが必要。上記）
- [x] `boccia_sim/world.py`: Gazebo のワールド（L2。コートと固定カメラ。`gazebo.launch.py camera:=true` で、カメラの画像から検出して投げるところまで確認済み）
- [x] カメラのキャリブレーション: `calibration.py`, `calibrate_camera_node.py`, `make_marker.py`（合成画像で確認済み。実物では未確認。下記）

## カメラの位置合わせ（キャリブレーション）

固定カメラでは、カメラがロボットから見てどこにあるか（`camera_extrinsics.yaml`）を正確に測る必要があります。
ずれると、その分だけ全部のボールの位置がずれます。カメラを付け直したり動かしたりしたら、毎回やり直してください。

**やり方**: 台の上の決まった位置（base_link 座標）に AR マーカー（ArUco）を 4 枚置いてカメラで撮ります。
画像の中のマーカーの角と、置いた位置から、OpenCV の `solvePnP` でカメラの位置・向きを逆算します（`boccia_perception/calibration.py`）。

1. **マーカーを印刷する**（A4 で 1 枚 1 ページ）。印刷は「実際のサイズ（100%）」で。「用紙に合わせる」にすると大きさが変わる。
   ```bash
   ros2 run boccia_perception make_marker \
     --config src/boccia/boccia_bringup/config/calibration_marker.yaml --out markers.pdf
   ```
2. **黒い四角の一辺を定規で測り**、`calibration_marker.yaml` の `size` を実測値に書き換える（1% ずれるとカメラの高さも 1% ずれる）。
3. **マーカーを置く**: `calibration_marker.yaml` の `markers` の位置（中心の x, y）に、平らに置く。
   - 紙の `+x` の矢印をロボットの正面（base_link の +x）に向ける（`yaw: 0` のとき）。
   - 置く位置は、メジャーでロボットの根元（base_link の原点）から測る。ここの誤差がそのまま結果の誤差になる。
   - 置きやすい場所に変えてよい（`calibration_marker.yaml` を書き換える）。なるべく広く離して、カメラに写る範囲に置く。
4. **求める**（ビルドしてから。30 枚の画像の平均を出して、自分で止まる）:
   ```bash
   ros2 launch boccia_bringup calibrate_camera.launch.py
   # 結果をファイルに書き出す場合
   ros2 launch boccia_bringup calibrate_camera.launch.py output:=$PWD/src/boccia/boccia_bringup/config/camera_extrinsics.yaml
   ```
5. 表示された内容を `boccia_bringup/config/camera_extrinsics.yaml` に書き写し、ビルドし直す。
6. **確かめる**: ボールを測った位置に置き、`ros2 topic echo /boccia/balls` の位置と比べる。

結果の見方:

- **写し直したときのずれ（画素）**: 求めたカメラの位置でマーカーの角を画像に写し直したときの、見つけた角とのずれ。1 画素くらいまでなら正常。2 画素を超えたら、`calibration_marker.yaml` の位置・向き・`size` が実物と合っているか確認する。
- 使えるマーカーが 2 枚未満だと求めない（1 枚だけだと向きの誤差が大きく、真上から見ると答えが裏返ることもある）。

合成画像での確認（`sim:=true`、2026-10-26）:

```bash
ros2 launch boccia_bringup calibrate_camera.launch.py sim:=true
```

合成カメラが今の `camera_extrinsics.yaml` の位置からマーカーを撮るので、同じ値が求まれば正常です。

- コート上の位置（ボールの中心の高さ）の誤差: **0.6 mm 以下**（`test_calibration.py` の `court_error`）
- カメラ自体の位置・向きには、数 mm・0.3° ほどの誤差が残る（例: x が 0.35 → 0.356）。カメラの「少し傾いている」と「少しずれている」は画像では見分けにくいため。ただし両方が打ち消し合うので、ボールの位置にはほとんど影響しない。
- 真下を向いたカメラ（pitch ≒ 90°）では、roll と yaw は差だけが意味を持つ（例: roll −0.16・yaw −0.16 は、roll 0・yaw 0 とほぼ同じ向き）。

## 段階 2 以降に向けた設計メモ

- **コート・ボールの寸法は `court.yaml` 1 か所**にまとめ、ROS のノードと MuJoCo の学習環境の両方から読む。シミュレーションと実機で寸法がずれないようにするため。
- **`MoveBall` アクション**は「置く・押す」だけ。投球は、力加減・角度を持つ別のアクション（`ThrowBall` など）を `boccia_interfaces` に足す。
- **`/boccia/score` の距離**は、投球の評価や強化学習の報酬にそのまま使える。
- 強化学習は CPU で行う（Intel 内蔵 GPU なので CUDA は使えない）。学習した方策は `crane_x7_rl` と同じく numpy だけで動く形で書き出せば、ROS 側で `.venv` なしに使える。

## ボールの大きさについて

実物のミニボッチャのボールは**直径 75 mm・重さ 210 g**（2026-10-26 に変更。前は 60 mm・90 g）。`court.yaml` はこの値にしている。ジャックボールも同じ大きさとしている（違えば `jack_diameter` を書き換える）。

**このグリッパーで持てる大きさのぎりぎり**:

- グリッパーの本体は `gripper_base_link` から 42 mm、閉じた指先は 84 mm のところまである（指の長さ 60 mm）。
- 本体にボールを当てないようにすると、ボールの中心は手先から 79.5 mm 以上離れる。そのため、指はボールの中心より少し上（数 mm）に当たり、210 g を摩擦で支える形になる（60 mm のボールでは中心のあたりを挟めていた）。
- 実機では、握る力が足りずに持ち上げや振りの途中で落とさないか、最初に確かめる必要がある。

75 mm・210 g のボールに合わせて変えた設定（Gazebo で確認）:

| 設定 | 60 mm → 75 mm | 理由 |
|---|---|---|
| `grasp_height` | 0.08 → 0.081 | 本体との隙間 1.5 mm（上の説明） |
| `approach_height` | 0.13 → 0.15 | 開いた指先が `keepout_height` より上を通るように |
| `lift_height` | 0.08 → 0.10 | 運ぶとき、ボールの下が `keepout_height` より上になるように（0.08 だと運ぶ経路の計画に失敗した） |
| `gripper_close` / `gripper_holding` | 0.43 / 0.52 → 0.54 / 0.61 | 指がボールに当たって止まる角度は 0.60〜0.65 rad で、ボールが少しずれているだけで変わる。閉じる目標は、どの場合もコントローラの許容誤差（0.1 rad）に入るよう 0.54 にした |
| `keepout_height` | 0.07 → 0.085 | ボールの高さが 7.5 cm になったため |
| `push_height` / `push_contact_offset` | 0.08 / 0.048 → 0.085 / 0.056 | 指先がボールの中心付近に当たる高さと、そのときの手とボールの中心の距離 |
| `place_clearance` / `push_clearance` / `push_reach_behind`（game_manager） | 7.5 / 8 / 12 cm → 9 / 9.5 / 13 cm | ボールが 15 mm 大きくなったため |
| `jack_standoff` / `game_clearance`（game_manager） | 7 / 7 cm → 8.5 / 8.5 cm | ボールの直径くらい |
| 試合のシナリオの置き場のボールの間隔 | 8 cm → 10 cm 以上 | つかむときに指が隣のボールに当たらないように |
| `throw_table.yaml` | 作り直し | 重さが 2.3 倍になり、飛び方が変わったため（下の結果） |

握れたかどうかの判定も変えた（`move_ball_server.py` の `grasp_ball`）:
指がボールに当たって止まると、グリッパーのコントローラは「止まった（stall）」として中止を返す（閉じる目標まで行けないため）。
それでも閉じる向きの指令は残っていて、指はボールを握り続ける。そこで、コントローラの結果ではなく、**指が `gripper_holding` ± 0.06 rad で止まったか**で判定する。
それより深く閉じていたら、ボールを取り逃しているので中止する（前は取り逃しても気づけなかった）。

`move_ball_server` は起動したときに `move_ball.yaml` を読むだけなので、`ros2 param set` で変えても効かない。書き換えたら起動し直す。

75 mm・210 g のボールでの結果（Gazebo、2026-10-26）:

- 置く 0.6 cm、押す 2.1 cm（押したあと少し行き過ぎる。60 mm では 0.8 cm / 1.0 cm）
- 狙って投げる（aim_test、コートの 6 か所 × 2 回、表と同じ置き場 (0.10, −0.30) から）: 止まった位置のずれ 平均 0.6 cm、最大 1.2 cm
- ただし、**同じ条件で投げても、3 回に 1 回くらい 4〜5 cm 手前に落ちる**（指が開くタイミングは毎回同じ）。指がボールの上の方を浅く挟んでいるので、手から離れる具合が 2 通りあるらしい。
- 1 試合（`scenario_game.yaml`、カメラで検出）: 3 球とも投げられたが、狙いより 5〜8 cm 手前に止まった（上の「手前に落ちる」が多く出た）。得点 0（青 9.1 cm、赤 9.4 cm）。
- 投げるときにつかむ向きが変わると、さらに 8 cm ほど手前に落ちた（隣のボールに指が当たらないよう手首を回したとき）。そこで、投げるときはなるべく既定の向き（表を測った向き）でつかむようにし、置き場のボールは指が開く向き（y）と直角の x 方向に並べる（`court.yaml` の `supply_area` のコメント）。

**投げの精度を上げるには**（今後）: 離れ方を安定させる（指を開く速さ、手首の角度、離す前に指を少しゆるめる など）か、実機では握り方そのもの（指先の形）を見直す。

## ライセンス

このディレクトリのコードは Apache License 2.0 です（各 `package.xml`）。
ロボットのモデル（`crane_x7_description`）は株式会社アールティの非商用使用許諾規約に従います。詳しくはリポジトリの [README.md](../../../README.md#ライセンス) を参照してください。
