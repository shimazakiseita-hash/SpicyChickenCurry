# SpicyChickenCurry

設計製作論実習３の 「SpicyChickenCurry 」チームのリポジトリです。

ロボットアーム CRANE-X7 を ROS 2 Lyrical で動かすためのワークスペースです。
MuJoCo で動作を学習し、Gazebo（シミュレーション）や実機で動かします。

## 動作環境

- Ubuntu 26.04
- ROS 2 Lyrical（`ros-lyrical-desktop`）
- Gazebo（`ros-lyrical-ros-gz`）

公式の crane_x7_ros は Ubuntu 24.04 + Jazzy 向けです。Lyrical で動かすために入れた修正は [UPSTREAM.md](UPSTREAM.md) にまとめています。

## ここから始める

作業時間は目安です。初回のビルドや学習にかかる時間は PC によって変わります。

### 1. 環境構築（初回は数十分）

ROS 2 Lyrical と Gazebo を入れ、このリポジトリを取得したら、ルートから実行します。

```bash
source /opt/ros/lyrical/setup.bash
sudo rosdep init   # 初めて rosdep を使う場合のみ
rosdep update
cd ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
ros2 pkg prefix boccia_bringup
```

最後のコマンドで、このワークスペースの `boccia_bringup` のインストール先が表示されれば準備完了です。
以下では各ターミナルをリポジトリのルートで開き、先にこの 2 行を実行します。

```bash
source /opt/ros/lyrical/setup.bash
source ros2_ws/install/setup.bash
```

### 2. Gazebo で試合（起動から 1 エンドまで十数分）

```bash
# ターミナル 1
ros2 launch boccia_bringup gazebo.launch.py \
  scenario:="$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_showcase.yaml" \
  style_mode:=rotate

# ターミナル 2
ros2 launch boccia_bringup match_web.launch.py use_look:=false use_sim_time:=true
```

[試合画面](http://localhost:8080) を開きます。Gazebo には机の上のアームと床のコート、ブラウザにはコート・ボール・残り球数が表示されます。「試合を始める」を押し、人の番ではコートをクリックして青い球を置き、「人が投げた」を押します。ロボットと人が 6 球ずつ投げると勝敗と得点が出ます。

`style_mode:=rotate` は上投げ → テイクバックの下投げ → サイドスローの順に試す発表用の設定です。その投げ方で投げられないときは次を試します。通常の配置を試すときは `scenario_match.yaml`（ジャックは根元から約 1.1 m）と `style_mode:=auto` を指定します。操作は [試合のルール](docs/match_rules.md)、設定と投球距離は [ボッチャの README](ros2_ws/src/boccia/README.md) にあります。

### 3. 実機で動かす（初回の動作確認は数十分、投球の測定は別）

[実機の手順](docs/real_robot.md) を上から進めます。RViz に実物と同じ姿勢が出て、手首のカメラで見に行くと認識したボールの位置が表示されます。実機の狙いの表を測って作ると、ブラウザの試合画面から狙って投げられます。

### 4. MuJoCo で作戦を学ぶ（準備は数分、学習は設定と PC による）

[MuJoCo の手順](mujoco/README.md) に沿って、床のコートで投げ方と狙う位置を学習します。学習が進むと端末に進み具合が出て、終了後に評価コマンドで相手ごとの得点と勝率を確認できます。新しい配置での学習結果は後で追記します。

## トラブルシューティング

### VS Code のターミナルから起動すると RViz / Gazebo が落ちる

`symbol lookup error: /snap/core20/.../libpthread.so.0` が出る場合、VS Code が snap 版で、その環境変数が引き継がれているのが原因です。
普通の端末から起動するか、VS Code のターミナルで先に次を実行してください。

```bash
unset GTK_PATH GTK_EXE_PREFIX GTK_IM_MODULE_FILE GDK_PIXBUF_MODULE_FILE GDK_PIXBUF_MODULEDIR GIO_MODULE_DIR GSETTINGS_SCHEMA_DIR LOCPATH
export XDG_DATA_DIRS="$XDG_DATA_DIRS_VSCODE_SNAP_ORIG" XDG_CONFIG_DIRS="$XDG_CONFIG_DIRS_VSCODE_SNAP_ORIG"
```

### `/usr/local` に単体版の rt_manipulators_cpp / DynamixelSDK を入れている場合

ワークスペースの `install/setup.bash` を source せずに実行すると、`/usr/local/lib` の古い方が読み込まれることがあります。
`ldd install/crane_x7_control/lib/libcrane_x7_hardware.so | grep -E "rt_manip|dynamixel"` でどちらが使われているか確認できます。

## ディレクトリ構成

```
ros2_ws/src/
├── crane_x7_description/      # rt-net: URDF・メッシュ
├── crane_x7_ros/              # rt-net: 制御・MoveIt・Gazebo・サンプル（Lyrical 向けに修正済み）
├── rt_manipulators_cpp_ros2/  # rt-net: 実機制御ライブラリ
├── crane_x7_rl/               # チーム: MuJoCo で学習した方策を動かすノード
└── boccia/                    # チーム: ミニボッチャ (6 パッケージ)
```

チームで作るパッケージは `ros2_ws/src/` の下に追加してください。rt-net のパッケージ（`crane_x7_*`、`rt_manipulators_cpp_ros2`）は、Lyrical 対応以外では書き換えないでください（理由は [UPSTREAM.md](UPSTREAM.md)）。

## ライセンス

このリポジトリには、ライセンスの異なるものが混ざっています。

| 対象 | ライセンス |
|---|---|
| `ros2_ws/src/crane_x7_description/`（CRANE-X7 の URDF・メッシュ） | 株式会社アールティ **非商用使用許諾規約**（[LICENSE](ros2_ws/src/crane_x7_description/LICENSE)） |
| `mujoco/models/crane_x7/`（上の URDF・メッシュから作った MuJoCo モデル） | 同上（元の規約に従う） |
| `ros2_ws/src/crane_x7_ros/`、`ros2_ws/src/rt_manipulators_cpp_ros2/` | Apache License 2.0（株式会社アールティ） |
| チームで作ったもの（`boccia/`、`crane_x7_rl/`、`mujoco/` のコードなど） | Apache License 2.0（各 `package.xml` に記載） |

