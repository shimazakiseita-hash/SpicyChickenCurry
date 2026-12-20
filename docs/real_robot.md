# 実機（CRANE-X7・RealSense）で動かす手順

CRANE-X7 の実機でミニボッチャを動かすための手順です。上から順に進めてください。

2026-11-02 に旧配置で把持・運搬・上投げと手首カメラでの検出を確認し、2026-12-07 に机から床への 3 種類の投球を測りました。測定値は [CSV の記録](data/README.md) にあります。

2026-12-19 に、高さ 72 cm の机の端から 10 cm 内側にアームの根元を置き、人と 1 試合を通しました（7 章）。学習した方針で狙いを決め、上投げだけを使いました。[MuJoCo の勝率比較](../mujoco/README.md#学習と評価) とは試合条件が異なります。

このときに分かったこと:

- **手首の RealSense（D435i）は、URDF に対して上下逆さまに付いています。** `real.launch.py` が検出に `camera_roll_correction_deg: 180` を渡して直しています。さらに残ったずれを `move_ball_real.yaml` の `look_bias_x: -0.03`、`look_bias_y: 0.07` で補正し、床の球で約 3 cm の誤差でした。カメラを付け直したら、置いた球の位置と見比べて測り直してください。
- **見に行く姿勢は 2 つだけ**（置き場の上と、コートの手前）にしています（`move_ball_real.yaml` の `look_joints`）。コートの奥を見る姿勢では肘のモーターが 47〜48°C になり、通信が止まりました。
- **置き場の球はカメラで探さず、決まった位置から取ります**（`court.yaml` の `supply_slots`、[試合のルール](match_rules.md)）。カメラでは 4〜8 cm ずれて、つかみ損ねました。
- **実機の狙いの表 `throw_table_real.yaml` は暫定です。** 上投げの 1.5・2.0 rad/s だけが実測で、ほかは Gazebo の値です。下投げは実機だと Gazebo より短く（2.0 rad/s で 0.45 m、Gazebo は 0.67 m）、サイドスローは左にずれます。試していない速さを避けるため、下投げは 3.0 rad/s、サイドスローは 2.5 rad/s までにしています。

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

**ROS の準備**は [ルートの README](../README.md#ここから始める) に従います。以下のコマンドはリポジトリのルートで、ROS とワークスペースを source した端末から実行します。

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

### 机と床の配置を合わせる

アームは高さ 72 cm の机に固定し、根元を机の前の端から 10 cm 内側に置きます (`move_ball.yaml` の `table_front_x: 0.10`)。床のコートは根元基準で x 0.60〜1.50 m、y −0.50〜+0.50 m です。`court.yaml` の `surface_z: -0.72` は根元から床までの高さです。ジャックは根元から前へ約 1.1 m に置き、ロボットの球は机の左後ろの `supply_area` に 3 個ずつ 2 列で並べます。机の端と床の高さ、置き場の位置が設定に合うことを測って確かめます。

### ボールの大きさ

`court.yaml` の `diameter`・`jack_diameter`・`mass` が実物と合っているか確かめます。ジャックボールは赤・青のボールと同じ大きさとしています。

## 3. アームを起動する

電源を入れ、**非常停止ボタンを解除**してから起動します。押されたままだとモーターに電力が届きません。

```bash
ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0
```

RViz が開き、モデルの姿勢が実物と同じなら成功です。起動するとアームは今の姿勢に力を入れるので、アームが倒れない姿勢にしてから起動してください。

**全部の関節が可動範囲の内側にある姿勢で起動してください。** 折りたたんだままの姿勢や、肘がまっすぐ伸びきった姿勢だと、範囲をわずかに超えていて、アームのコントローラが止まります（`Joint position is out of bounds`）。止めるときは、アームを手で支えてから Ctrl+C を押します。止めても力は完全には抜けず弱くなるだけなので、手で範囲の内側に動かしてから起動し直します。重いときは、支えて非常停止を押すと脱力します。

MoveBall などを始める前に、RViz でアームを home に戻します: **Planning** タブの **Start State** を `<current>` に選び直す → **Goal State** を `home` → **Plan** で動きを確かめる → **Execute**。手が低い位置にあると、コートの上の立ち入り禁止の箱と重なって、計画に失敗します。

`/dev/ttyUSB0` が無いときは、`ls /dev/ttyUSB*` で確かめます。

## 4. 75 mm のボールを持てるか確かめる（一番大事）

このグリッパーの指は長さ 60 mm しかなく、直径 75 mm のボールの中心より少し上を挟むことになります。210 g を摩擦で支える形なので、使うボールで握り方を確認します。次の 3 段階で確かめてください。どこかで落とすなら、先へ進まずに握り方を見直します（指先に滑り止めを貼る、指先の部品を作る、など）。

### 段階 1: 手で持たせて、指の止まる角度を測る

別のターミナルで、ボールを手で指の間に持ち、グリッパーを閉じます。

```bash
# 開く
ros2 action send_goal /crane_x7_gripper_controller/gripper_cmd control_msgs/action/ParallelGripperCommand \
  "{command: {name: [crane_x7_gripper_finger_a_joint], position: [0.9]}}"
# 閉じる (ボールで止まる。「失敗」と出ても、指が止まっていればよい)
ros2 action send_goal /crane_x7_gripper_controller/gripper_cmd control_msgs/action/ParallelGripperCommand \
  "{command: {name: [crane_x7_gripper_finger_a_joint], position: [0.47]}}"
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
ros2 launch boccia_bringup manipulation.launch.py real:=true

# 赤ボール (0.25, 0.0) を (0.35, 0.05) に置く
ros2 action send_goal /boccia/move_ball boccia_interfaces/action/MoveBall \
  "{ball: {type: 2, position: {x: 0.25, y: 0.0, z: 0.0375}, diameter: 0.075}, target: {x: 0.35, y: 0.05}, target_frame: base_link, mode: 0}" --feedback
```

確かめること: 指や本体がボールを押して動かさないか。持ち上げて運ぶ途中で落とさないか。目標からどれだけずれて置けたか。

### 段階 3: 遅い速度で投げる

机の左後ろの測定位置（`court.yaml` の `supply`）に球を置き、指定した速さで上投げします。`swing_speed` を **0.5 から始めて**、落とさないことを確かめながら 1.0、1.5 と上げます。

```bash
ros2 action send_goal /boccia/throw_ball boccia_interfaces/action/ThrowBall \
  "{ball: {type: 2, position: {x: -0.10, y: 0.35, z: 0.0375}, diameter: 0.075}, style: 0, direction: 0.0, swing_speed: 0.5, release_tilt: 0.0}" --feedback
```

確かめること: 振りかぶるときや振っている途中でボールが抜けないか（腕が上を向くので、一番落としやすい）。指を開いたところで手から離れるか。落ちる位置が毎回同じか。

旧配置の結果は [過去の測定と学習結果](results.md) にあります。次の手順に進む前に、このアーム動作のサーバを終了します。

## 5. 手首のカメラで見に行く

### アームを動かさずに、認識だけ試す

見に行く前に、手首のカメラで色と位置が正しく出るかを確かめます。アームは起動したときの姿勢のまま動きません。

```bash
# ターミナル 1: アームと手首の RealSense
ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0
# ターミナル 2: 検出だけ (with_arm:=false なら、投げる・見に行くサーバは起動しない)
ros2 launch boccia_bringup real.launch.py with_arm:=false
# ターミナル 3: 結果とカメラの画像
ros2 topic echo /boccia/balls          # type 1 白、2 赤、3 青。位置は base_link [m]
ros2 run rqt_image_view rqt_image_view /camera/color/image_raw
```

写っているボールの数と色、位置 (巻き尺で測った値と数 cm 以内か) を確かめます。色が合わないときは `boccia_perception/config/ball_detector.yaml` の色の範囲を照明に合わせます。
アームを使わずに RealSense だけを試すときは `ros2 launch boccia_bringup camera.launch.py` と `ball_detector_node` (同じ yaml) を起動します。カメラの位置は固定カメラの設定値になるので、確かめられるのは数と色だけです。


手首に付けた RealSense D435i は `wrist_arm.launch.py` でアームと一緒に起動します (D415 に付け替えたら `camera:=d415`)。その端末を動かしたまま、別の端末で次を実行します。

```bash
ros2 launch boccia_bringup real.launch.py
```

別の端末で検出結果を待ち受け、さらに別の端末から見に行くよう依頼します。

```bash
ros2 topic echo --once /boccia/seen_balls --qos-durability transient_local

# さらに別のターミナル
ros2 service call /boccia/look std_srvs/srv/Trigger
```

[plan_look_poses.py](tools/plan_look_poses.py) で、床のコートと置き場を見渡す姿勢を計算して `move_ball.yaml` の `look_joints` に入れています。実機では、このうち 2 つの姿勢だけを `move_ball_real.yaml` で使っています（冒頭の 2026-12-19 のメモ）。姿勢を変えたら、最初はボールを持たせずに、アームの動く範囲を確認しながら試します。検出結果が出たら、測った球の位置と見比べます。`ball_detector.yaml` の色の範囲は、実物の照明に合わせます。

## 6. 狙って投げるための表を作る

`real_throw_sweep` で上投げ（`overhand`）、テイクバックの下投げ（`pendulum`）、サイドスロー（`sidearm`）を測ります。下は上投げを遅い速度で測る例です。毎回、コートを空にし、置き場に球を戻してから端末の案内に従います。

```bash
ros2 run boccia_manipulation real_throw_sweep --style overhand --speeds 0.5 \
  --manual --out "docs/data/real_overhand_$(date +%Y%m%d).csv"
```

| オプション | 使い方 |
|---|---|
| `--manual` | 球が止まってから、根元から見た床上の x（前）・y（左）を m で測って入力する。省略すると投球後にカメラで見に行く |
| `--look` | 投球前に置き場を見に行き、見えた自分の球のうち根元に一番近い球をつかむ。省略すると `court.yaml` の `supply` または `--ball-x`・`--ball-y` を使う |
| `--leads` | 指を開く指令を何秒早めるかを指定する。複数の値を比べられる |

`--manual` と `--look` は一緒に使えます。成功した回は停止位置 `final_x`・`final_y` が記録され、失敗した回も `status` とともに CSV に残ります。

実機の各投げ方の CSV をそろえたら、次のように停止位置の表を作ります。例では 2026-12-07 の CSV を指定しています。この例は確認用の一時ファイルに書き出します。リポジトリの実機用の表は上投げの実測 2 点と Gazebo の値を組み合わせており、この例の出力とは異なります。この記録は条件ごとの成功が 1 回なので、`--min-count 1` で暫定の表を作ります。試合に使う表は同じ条件を繰り返し測り、入力ファイル名を置き換えて、既定の成功 2 回以上で作ります。

```bash
out_dir=$(mktemp -d)
ros2 run boccia_manipulation make_throw_table \
  docs/data/real_desk_overhand_20261207.csv \
  docs/data/real_desk_pendulum_20261207.csv \
  docs/data/real_desk_sidearm_20261207.csv \
  --min-count 1 --out "$out_dir/throw_table_real.yaml" \
  --note "実機・机から床（2026-12-07）"
```

[move_ball_real.yaml](../ros2_ws/src/boccia/boccia_manipulation/config/move_ball_real.yaml) に実機の値と表のファイル名があります。試合用に各条件を繰り返し測って検証した表を `boccia_manipulation` のインストール先の `share/boccia_manipulation/config/` に反映し、アーム動作のサーバを起動し直します。実機の狙い投げは表が無ければ断られます。

## 7. 1 試合を行う

3 つのターミナルで起動します。どのターミナルでも、先に `source ros2_ws/install/setup.bash` と、同じ `ROS_DOMAIN_ID` の `export` をしておきます（そろっていないと、カメラやアームが見えません）。

```bash
# ターミナル 1: アームと手首の RealSense
ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0
# ターミナル 2: 検出・アーム動作・試合進行 (実機の狙いの表 throw_table_real.yaml を自動で使う)
ros2 launch boccia_bringup real.launch.py
# ターミナル 3: 試合の画面
ros2 launch boccia_bringup match_web.launch.py
```

上の起動例は既定のルールで狙います。12 月 19 日に使用した学習済みの方針と上投げの組み合わせとは区別してください。[同梱の方針を Gazebo で確認する手順](../ros2_ws/src/boccia/README.md#学習した作戦を使う) も参照してください。

ターミナル 2 は、1 で RViz にアームが出てから 30 秒ほど待って起動し、「アクションサーバを起動しました」が出てからさらに 15 秒ほど待って試合を始めます。早すぎると、見に行くときに `Action client not connected` で失敗します。そのときは 1 と 2 を両方止めて、起動し直します。

ロボットの球 6 個は、`supply_slots` の位置に置きます（[試合のルール](match_rules.md)）。[http://localhost:8080](http://localhost:8080) で「試合を始める」を押します。人の番ではアームが停止してから投げ、コートから手を離して「人が投げた」を押します。両側が 6 球投げ終わると勝敗と得点が出ます。一時停止と中断の操作は [試合のルール](match_rules.md) を参照してください。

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
