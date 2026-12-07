# 実機（CRANE-X7・RealSense）で動かす手順

CRANE-X7 の実機でミニボッチャを動かすための手順です。上から順に進めてください。

> **実機での確認状況（2026-11-02）:** 4 章の段階 1〜3（握る、つかんで運んで置く、上投げ 0.5〜1.5 rad/s）までは実機で確かめました。5 章より後は、まだ実機で試していません。

## 動かす前に必ず読む（安全）

- **アームが届く範囲に人が入らない。** 投げるときはアームが速く動きます。腕を伸ばすと根元から 0.7 m ほど届くので、その範囲に顔や手、パソコンを置かないでください。
- **すぐ電源を切れる人を 1 人決める。** 異常な動きをしたら、電源を切ります。切るとアームは重力で落ちるので、下に手を入れないでください。
- **ボールが飛ぶ方向に人を立たせない。** 210 g のボールが、落ちて転がったり、手から早く抜けて思わぬ方向へ飛んだりします。
- **最初は必ず遅い速度で動かす。** 下の「速度を下げる」を先にやります。
- **指でボールを握ったまま放置しない。** 指のモーターに力がかかり続けます。モーターが熱いときは止めて冷まします。

同じネットワークに別のチームの ROS があると、指令が混ざることがあります。ターミナルごとに、チームで決めた番号を設定してください。

```bash
export ROS_DOMAIN_ID=42   # 例。他のチームと違う番号にする
```

## 1. 準備（最初の 1 回だけ）

**USB ポートを使う権限:**

```bash
sudo usermod -aG dialout $USER
sudo reboot               # ログアウトだけでは反映されないことがある
id -nG | grep dialout     # dialout と出れば OK
```

**USB の遅延の設定:** 200 Hz で制御するのに必要です。

```bash
sudo cp docs/udev/99-crane-x7-latency.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules
# CRANE-X7 の USB を挿し直してから、確かめる
cat /sys/bus/usb-serial/devices/ttyUSB0/latency_timer   # 1 と出れば OK
```

**ビルド:** リポジトリの [README.md](../README.md) のセットアップが済んでいる前提です。

```bash
cd ros2_ws
colcon build --symlink-install
source install/setup.bash
```

VS Code（snap 版）のターミナルからだと RViz が起動しないことがあります。普通のターミナルを使ってください。

## 2. 設定を実機に合わせる

書き換えたらビルドし、`move_ball_server` を起動し直してください。起動したときに読むだけなので、`ros2 param set` で変えても効きません。

### 速度を下げる

実機の値は `boccia_manipulation/config/move_ball_real.yaml` にあります（`real.launch.py` が `move_ball.yaml` のあとに読んで上書きする）。今は最初の確認用に、次の遅い値になっています。慣れたら少しずつ上げます。

```yaml
velocity_scaling: 0.1       # もとは 0.3
acceleration_scaling: 0.1   # もとは 0.3
swing_accel: 2.0            # もとは 5.0
```

### 台の高さを確かめる

`court.yaml` の `surface_z` は、`base_link`（ロボットの底面）から見た台の面の高さです。

- ロボットとボールが同じ面の上にあれば `0.0` のままです。
- ロボットを板などの上に載せているなら、段差の分を測って書きます（ボールの面が低ければマイナス）。
- ここが数 mm ずれると、指が台に当たったり、ボールを浅くつかんだりします。

### ボールの大きさ

`court.yaml` の `diameter`・`jack_diameter`・`mass` が実物と合っているか確かめます。ジャックボールは赤・青のボールと同じ大きさとしています。

## 3. アームを起動する

電源を入れ、**非常停止ボタンを解除**してから起動します。押されたままだとモーターに電力が届きません。

```bash
ros2 launch crane_x7_examples demo.launch.py port_name:=/dev/ttyUSB0
```

RViz が開き、モデルの姿勢が実物と同じなら成功です。起動するとアームは今の姿勢に力を入れるので、アームが倒れない姿勢にしてから起動してください。

**全部の関節が可動範囲の内側にある姿勢で起動してください。** 折りたたんだままの姿勢や、肘がまっすぐ伸びきった姿勢だと、範囲をわずかに超えていて、アームのコントローラが止まります（`Joint position is out of bounds`）。止めるときは、アームを手で支えてから Ctrl+C を押します。止めても力は完全には抜けず弱くなるだけなので、手で範囲の内側に動かしてから起動し直します。重いときは、支えて非常停止を押すと脱力します。

MoveBall などを始める前に、RViz でアームを home に戻します: **Planning** タブの **Start State** を `<current>` に選び直す → **Goal State** を `home` → **Plan** で動きを確かめる → **Execute**。手が低い位置にあると、コートの上の立ち入り禁止の箱と重なって、計画に失敗します。

`/dev/ttyUSB0` が無いときは、`ls /dev/ttyUSB*` で確かめます。

## 4. 75 mm のボールを持てるか確かめる（一番大事）

このグリッパーの指は長さ 60 mm しかなく、直径 75 mm のボールの中心より少し上を挟むことになります。210 g を摩擦で支える形なので、**実機で持てるかは分かっていません**。次の 3 段階で確かめてください。どこかで落とすなら、先へ進まずに握り方を見直します（指先に滑り止めを貼る、指先の部品を作る、など）。

### 段階 1: 手で持たせて、指の止まる角度を測る

別のターミナルで、ボールを手で指の間に持ち、グリッパーを閉じます。

```bash
# 開く
ros2 action send_goal /crane_x7_gripper_controller/gripper_cmd control_msgs/action/ParallelGripperCommand \
  "{command: {name: [crane_x7_gripper_finger_a_joint], position: [0.9]}}"
# 閉じる (ボールで止まる。「失敗」と出ても、指が止まっていればよい)
ros2 action send_goal /crane_x7_gripper_controller/gripper_cmd control_msgs/action/ParallelGripperCommand \
  "{command: {name: [crane_x7_gripper_finger_a_joint], position: [0.54]}}"
# 指の角度を見る (name の crane_x7_gripper_finger_a_joint と同じ順番の position)
ros2 topic echo --once /joint_states
```

測った角度を `move_ball_real.yaml` に書きます。

- `gripper_close`: しっかり握れた閉じる目標（実機では 0.47）
- `gripper_holding`: そのとき指が止まった角度（実機では 0.52。Gazebo では 0.61）
- `grasp_angle_tolerance`: `gripper_holding` と `gripper_close` の差より小さい値（実機では 0.04）。ボールを取り逃して目標まで閉じたことを見分けるため

閉じる目標を深くすると、ボールが少しつぶれて指の角度も変わるので、実際に使う目標で測ります。

`gripper_holding` が合っていないと、「ボールをつかめませんでした」と出て止まります。

確かめること: 手を離してもボールが落ちないか。手で軽く引っぱっても抜けないか。

### 段階 2: つかんで運んで置く

ボールを台の上の測った位置に手で置き、別のターミナルでアーム動作だけを起動して試します。

```bash
# アーム動作のサーバ (カメラは使わない)
ros2 launch boccia_bringup manipulation.launch.py

# 赤ボール (0.25, 0.0) を (0.35, 0.05) に置く
ros2 action send_goal /boccia/move_ball boccia_interfaces/action/MoveBall \
  "{ball: {type: 2, position: {x: 0.25, y: 0.0, z: 0.0375}, diameter: 0.075}, target: {x: 0.35, y: 0.05}, target_frame: base_link, mode: 0}" --feedback
```

確かめること: 指や本体がボールを押して動かさないか。持ち上げて運ぶ途中で落とさないか。目標からどれだけずれて置けたか。

### 段階 3: 遅い速度で投げる

指定した速さで投げます（`aim` は使わない）。`swing_speed` を **0.5 から始めて**、落とさないことを確かめながら 1.0、1.5 と上げます。

```bash
ros2 action send_goal /boccia/throw_ball boccia_interfaces/action/ThrowBall \
  "{ball: {type: 2, position: {x: 0.10, y: -0.30, z: 0.0375}, diameter: 0.075}, style: 0, direction: 0.0, swing_speed: 0.5, release_tilt: 0.0}" --feedback
```

確かめること: 振りかぶるときや振っている途中でボールが抜けないか（腕が上を向くので、一番落としやすい）。指を開いたところで手から離れるか。落ちる位置が毎回同じか。

Gazebo では、同じ条件でも 3 回に 1 回くらい 4〜5 cm 手前に落ちました。実機でも起きるかを見てください。

**下投げは肘の負荷が大きいです。** 0.8 rad/s を何回か投げたあと、肘のモーターが過負荷エラーで止まりました（温度は 44°C）。これ以上強く振らないでください。遠くへは、肘をほとんど動かさない上投げを使います（2.0 rad/s で 50 cm 届き、過負荷は出ていません）。

肘（`throw_elbow`）は −0.1 rad にしています。0（まっすぐ）だと可動範囲の上限ちょうどで、1.0 rad/s で肘が勢いで反って上限を超え、コントローラが止まりました。

## 5. カメラ（手首の RealSense D415）

**実機のカメラは手首に付いた D415 です**（コートの上に固定する前提で作った部分もありますが、本番は手首）。2026-11-02 に、見に行く → 見つける → つかんで運ぶ、まで実機で確かめました。

```bash
# アーム + 手首の D415 (demo.launch.py の代わり. demo.launch.py の use_d435:=true は D435 しか探さないので D415 が開けない)
ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0
# 検出・得点・試合進行・アーム動作 (use_look:=true で、試合中は 1 球ごとに見に行く)
ros2 launch boccia_bringup real.launch.py
# アームが見る姿勢 (move_ball.yaml の look_joints) を回ってボールを探し、/boccia/seen_balls に出す
ros2 service call /boccia/look std_srvs/srv/Trigger
ros2 topic echo --once /boccia/seen_balls
```

- 手首のカメラは近すぎて深度が測れないことが多いので、ボールの位置は「視線と台の高さの交点」で求める（`ball_detector.yaml` の `position_method: plane`）。
- 手を真下に向けると高さ 32 cm までしか届かず狭いので、手を斜めにして見下ろす。肩をプラスにすると肘が後ろへ下がり、**肩 +1.0 では肘が根元の後ろの固定ネジに当たった**。今の見る姿勢は肩 +0.5。
- 見た位置のずれは `look_bias_x`（今は +0.01）。つかんだときに指の中でボールが前後にずれる量から決める。
- 実機は手が指令より 3 cm ほど低くなる（重力）。そのため `approach_height` を 0.19 にしている。
- 色の範囲は実物の照明で合わせた（白いボール S 12 / V 194、台 S 28 / V 136）。

以下はカメラをコートの上に固定する場合の手順です（`real.launch.py fixed_camera:=true use_look:=false`）。

## 5'. カメラをコートの上に固定する場合

1. RealSense をコートの上に固定し、[ボッチャの README](../ros2_ws/src/boccia/README.md) の「カメラの位置合わせ」のとおりに `camera_extrinsics.yaml` を求めます。
2. 全体を起動します（RealSense・ボール検出・得点・試合進行・アーム動作）。段階 2 のアーム動作のサーバは止めてから起動してください。

   ```bash
   ros2 launch boccia_bringup real.launch.py
   ros2 topic echo /boccia/balls
   ```

3. ボールを測った位置に置き、`/boccia/balls` の位置と比べます。
4. ボールが見つからないときは、`ball_detector.yaml` の色の範囲（HSV）を実物の照明に合わせます。ジャック（白）は、明るい台や反射と間違えやすいです。

## 6. 狙って投げるための表を作る

`throw_table.yaml` は Gazebo で測った値です。実機では飛び方が違うので、作り直します。

**`throw_sweep` と `aim_test` は Gazebo 専用で、実機では動きません**（Gazebo からボールを置き直し、位置を読むため）。実機では `real_throw_sweep` を使います（**まだ実機で試していません**）。

```bash
# 記録は消えないように、リポジトリの中に保存する
ros2 run boccia_manipulation real_throw_sweep --speeds 1.0 1.5 2.0 --release-tilts 0.0 -0.15 --repeats 2 \
  --out ~/dev/SpicyChickenCurry/docs/data/real_throw_$(date +%Y%m%d).csv
```

1 回ごとに次をくり返します。

1. ボールを置き場 (0.10, −0.30) に置き、コートを空にして Enter
2. ロボットが投げる（向き 0、`aim` は使わない）
3. 止まるのを待って `/boccia/look` で見に行き、コートの中の自分のボールの位置を記録する（コートの中に 1 個だけのはず）
4. ボールを拾う

記録は `throw_sweep` と同じ列に `status`（`ok` / `timeout` / `throw_failed` / `not_found` / `ambiguous`）を足した CSV で、失敗した回も 1 行残ります。最初に落ちた位置は測れないので `landing_x/y` は `nan` で、表は止まった位置（`final_x/y`）の `ok` の回だけから作ります。`move_ball_real.yaml` の `throw_table` は初めから `throw_table_real.yaml` になっていて、**このファイルが無い間は、実機の aim（狙って投げる）は断られます**（Gazebo の表で投げて外さないため）。

```bash
ros2 run boccia_manipulation make_throw_table ~/dev/SpicyChickenCurry/docs/data/real_throw_<日付>.csv \
  --out src/boccia/boccia_manipulation/config/throw_table_real.yaml --note "実機 (日付)"
```

`boccia_game` の `throw_min_reach`・`throw_max_reach` も、表の範囲に合わせます（`match_node` と `game_manager` のパラメータ）。

## 7. 1 試合を行う

ボールを置き場（`court.yaml` の `supply_area`）に、**x 方向に 10 cm 間隔で**並べます。指は y 方向に開くので、y 方向に並べると隣のボールに当たり、つかむ向きが変わって狙いがずれます。

```bash
ros2 service call /boccia/play_game std_srvs/srv/Trigger   # 始める
ros2 service call /boccia/stop_game std_srvs/srv/Trigger   # 止める (投げている 1 球は最後まで投げる)
```

## 困ったとき

| 症状 | 確かめること |
|---|---|
| `/dev/ttyUSB0` が開けない | dialout に入っているか、USB が挿さっているか、ほかのプログラムが使っていないか |
| `There is no status packet!` が全部のモーターで出る | **非常停止ボタンが押されたままになっていないか**。次に電源、USB の変換器とアームの間のケーブル。`rt_manipulators_cpp` をビルドし直したか（Ubuntu 26.04 では、修正前のものだと通信速度が正しく設定されず、同じエラーになる。[UPSTREAM.md](../UPSTREAM.md) 参照） |
| 「ボールをつかめませんでした」 | `gripper_holding` が実物と合っているか（段階 1）、ボールの位置がずれていないか |
| 「グリッパーを閉じる の実行に失敗」 | `gripper_close` が止まる角度より 0.1 rad 以上深いと、失敗扱いになる（判定は指の角度で行うので、止まる角度が合っていれば進む） |
| 「計画に失敗しました」 | アームが変な姿勢で止まっていないか。止まったら、RViz などで home 姿勢に戻す |
| 何も指令していないのに関節が折れて、`out of bounds` で止まる | モーターの過負荷エラーで力が抜けている。launch を止めてから `python3 docs/tools/dxl_status.py` で確かめる（読むだけで、アームは動かない）。アームを支えて非常停止を押して解除すると、エラーが消える |
| 急に脱力して、ログに `Failed to sync read from servo motors` | モーターとの通信が切れて、ROS がアームを止めた。(1) 非常停止が押された (モーターの電気が切れる)、(2) **USB の接続が切れた** (2026-12-07 に速く振ったときに 2 回。`journalctl -k` に `USB disconnect`・`error -71`。つなぎ直すと `/dev/ttyUSB1` などに名前が変わる)。USB ケーブルはアームが動いても引っ張られないように台座の根元で机に留め、短いケーブルで PC に直接挿す。`ls /dev/ttyUSB*` で名前を確かめて `port_name:=` に指定する |
| RViz で Plan しても動かない、ログに `Start state out of bounds` | 関節が可動範囲をわずかに超えている (後ろに倒れきった肩など)。アームを支えて launch を止め、範囲の内側に動かしてから起動し直す |
| 投げたあとグリッパーの計画が失敗し、`gripper_finger_a_joint ... outside bounds` | 速く振ったとき (特にサイドスロー) に、ボールが指を押し広げて上限 (1.5708 rad) まで開いた。MoveIt を通さずに指を戻す: `ros2 action send_goal /crane_x7_gripper_controller/gripper_cmd control_msgs/action/ParallelGripperCommand "{command: {name: [crane_x7_gripper_finger_a_joint], position: [0.9], effort: [10.0]}}"`。このとき、ボールが離れる時刻は指を開く指令ではなく押し広げた瞬間で決まるので、狙いがずれる |
| 「可動範囲を超えます」 | 振る速さを下げるか、離す角度を変える |
| `Joint position is out of bounds` でアームが動かなくなる | 関節が範囲を超えて、アームのコントローラが止まっている。起動し直す（3 章）。振っているときに肘で起きたら、`throw_elbow` をもっと曲げる（−0.1 で 1.5 rad/s まで動いた） |
| `Invalid Trajectory: start point deviates` | RViz の **Start State** を `<current>` に選び直してから Plan する |
| 「計画に失敗しました」で `boccia_court_keepout` と出る | 手やボールが低すぎる。home に戻してから始める |
| 検出が余計に出る | アームの赤い部品を見ていないか（アームを home に戻す）。`max_height_error` で高さの範囲を確かめる |
| 通信がおかしい | `ROS_DOMAIN_ID` がターミナルでそろっているか。`kill -9` のあとなら `fastdds shm clean` |
