# SpicyChickenCurry

千葉工業大学「ロボット設計製作論実習3」（知能コース）で、CRANE-X7 と人がミニボッチャで対戦する ROS 2 パッケージを作りました。手首のカメラで球を見つけ、狙う位置を決め、机の上から床のコートへ投げます。赤がロボット、青が人で、各 6 球です。

## 目的別の入口

| やりたいこと | 最初に開くもの |
|---|---|
| Gazebo で 1 試合動かす | [ここから始める](#ここから始める) |
| Ubuntu 26.04 と ROS 2 Lyrical で CRANE-X7 を動かす | [移植記録](UPSTREAM.md)・[パッチ](docs/patches/) |
| 実機を動かす、動かない原因を調べる | [実機の準備・動作確認・トラブル対処](docs/real_robot.md) |
| 試合の進め方や画面の操作を知る | [ルールと操作](docs/match_rules.md) |
| 狙った距離に投げる処理を改造する | [パッケージ構成](ros2_ws/src/boccia/README.md)・[投球制御のコードと設定表](ros2_ws/src/boccia/README.md#投球制御を改造する) |
| 学習済みの作戦を試す | [再学習せずに Gazebo で使う](ros2_ws/src/boccia/README.md#学習した作戦を使う) |
| 作戦を学習し、相手別の勝率を比較する | [MuJoCo の学習条件・評価コマンド・結果](mujoco/README.md#ミニボッチャの作戦どこに投げるか) |
| 実機と Gazebo の測定値を比較する | [CSV と集計方法](docs/data/README.md)・[実験結果と開発で得た知見](docs/results.md) |

## 実機とシミュレーションで確認したこと

- **実機**では高さ 72 cm の机から直径 75 mm、重さ 210 g の球を投げます。2026 年 12 月 19 日は学習した方針で狙いを決め、上投げで人と 1 試合を通しました。実機用の投球表で実測値を使っているのは上投げの 2 点です。下投げと横投げは調整が残っています。
- **Gazebo** では実機と同じ ROS 2 のプログラムで試合全体を確認し、腕を振る速さと球が止まる位置の対応表を作りました。
- **MuJoCo** では Gazebo の投球記録を使って作戦を学習・評価しました。上投げに限ったルールと比べ、学習した方針の後攻勝率は相手によって 15〜21 ポイント高くなりました。実機での勝率の差は検証していません。

## 動作環境

- Ubuntu 26.04
- ROS 2 Lyrical（`ros-lyrical-desktop`）
- Gazebo（`ros-lyrical-ros-gz`）

公式の crane_x7_ros は Ubuntu 24.04 + Jazzy 向けです。Lyrical で動かすために入れた修正は [UPSTREAM.md](UPSTREAM.md) にまとめています。

## ここから始める

作業時間は目安です。初回のビルドや学習にかかる時間は PC によって変わります。

### 1. 環境構築（初回は数十分）

ROS 2 Lyrical と Gazebo をインストールします。まだリポジトリを取得していない場合は、次のコマンドで取得します。

```bash
git clone --recursive https://github.com/shimazakiseita-hash/SpicyChickenCurry.git
cd SpicyChickenCurry
```

`--recursive` を付けると、CRANE-X7 の URDF・メッシュ（`ros2_ws/src/crane_x7_description`、アールティのリポジトリ）もサブモジュールとして一緒に取得します。
付け忘れたときや、`crane_x7_description` が空のときは、リポジトリのルートで `git submodule update --init` を実行してください。

リポジトリのルートで次を実行します。

```bash
source /opt/ros/lyrical/setup.bash
sudo rosdep init   # 初めて rosdep を使う場合のみ
rosdep update
cd ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
ros2 pkg prefix boccia_bringup
cd ..
```

`ros2 pkg prefix` で、このワークスペースの `boccia_bringup` のインストール先が表示されれば準備完了です。
以下では各ターミナルをリポジトリのルートで開き、先にこの 2 行を実行します。

```bash
source /opt/ros/lyrical/setup.bash
source ros2_ws/install/setup.bash
```

### 2. Gazebo で試合（起動から 1 エンドまで数分）

```bash
# ターミナル 1
ros2 launch boccia_bringup gazebo.launch.py \
  scenario:="$(ros2 pkg prefix boccia_sim)/share/boccia_sim/config/scenario_showcase.yaml"

# ターミナル 2
ros2 launch boccia_bringup match_web.launch.py use_look:=false use_sim_time:=true
```

[試合画面](http://localhost:8080) を開きます。Gazebo には机の上のアームと床のコート、ブラウザにはコート・ボール・残り球数が表示されます。「試合を始める」を押し、人の番ではコートをクリックして青い球を置き、「人が投げた」を押します。ロボットと人が 6 球ずつ投げると勝敗と得点が出ます。

ターミナル 1 に足せる主な引数:

| 引数 | 意味 |
|---|---|
| `strategy:=learned` | 狙う場所を、強化学習した方針で決める（既定は `rule`） |
| `style_mode:=auto`（既定） | 状況で投げ方を選ぶ。最初の 3 球では、まだ使っていない投げ方を優先する（`ensure_all_styles`） |
| `style_mode:=rotate` | 上投げ → 下投げ → サイドスローの順に使う |
| `clean_gui:=true` | Gazebo を 3D の画面だけで開く（録画・発表用） |
| `scenario:=…/scenario_match.yaml` | ジャックを根元から約 1.1 m に置く通常の配置 |

操作は [試合のルール](docs/match_rules.md)、設定と投球距離は [ボッチャの README](ros2_ws/src/boccia/README.md) にあります。

### 3. 実機で動かす（初回の動作確認は数十分、投球の測定は別）

[実機の手順](docs/real_robot.md) を上から進めます。RViz に実物と同じ姿勢が出て、手首のカメラで見に行くと認識したボールの位置が表示されます。実機の狙いの表を測って作ると、ブラウザの試合画面から狙って投げられます。

### 4. MuJoCo で作戦を学ぶ（準備は数分、学習は設定と PC による）

[MuJoCo の手順](mujoco/README.md#ミニボッチャの作戦どこに投げるか) に学習・評価・書き出しのコマンドを掲載しています。発表のグラフは学習時の乱数シードを変えた 3 回の平均です。試合用の [学習済みモデル](ros2_ws/src/boccia/boccia_game/policies/strategy_v1.npz) はそのうち seed 0 のものです。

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
`ldd ros2_ws/install/crane_x7_control/lib/libcrane_x7_hardware.so | grep -E "rt_manip|dynamixel"` でどちらが使われているか確認できます。

## ディレクトリ構成

```
ros2_ws/src/
├── crane_x7_description/      # rt-net: URDF・メッシュ（サブモジュール）
├── crane_x7_ros/              # rt-net: 制御・MoveIt・Gazebo・サンプル（Lyrical 向けに修正済み）
├── rt_manipulators_cpp_ros2/  # rt-net: 実機制御ライブラリ
├── crane_x7_rl/               # チーム: MuJoCo で学習した方策を動かすノード
└── boccia/                    # チーム: ミニボッチャ (6 パッケージ)
```

チームで作るパッケージは `ros2_ws/src/` の下に追加してください。rt-net のパッケージ（`crane_x7_description`、`crane_x7_ros`、`rt_manipulators_cpp_ros2`）は、Lyrical 対応以外では書き換えないでください（理由は [UPSTREAM.md](UPSTREAM.md)）。

最新の内容は `main` ブランチにあります。ほかのブランチ（`fix/…`）は、メンバーが作業に使ったものです。

## ライセンス

このリポジトリには、ライセンスの異なるものが混ざっています。

| 対象 | ライセンス |
|---|---|
| `ros2_ws/src/crane_x7_description/`（CRANE-X7 の URDF・メッシュ） | 株式会社アールティ **非商用使用許諾規約**（サブモジュール。ファイルはこのリポジトリには入っておらず、[rt-net/crane_x7_description](https://github.com/rt-net/crane_x7_description) から取得する。規約は取得後の `LICENSE`） |
| `mujoco/models/crane_x7/`（上の URDF・メッシュから作った MuJoCo モデル） | 同上（元の規約に従う）。このリポジトリには入れず、各自 `urdf_to_mjcf.py` で作る（[mujoco/README.md](mujoco/README.md#セットアップ)） |
| `ros2_ws/src/crane_x7_ros/`、`ros2_ws/src/rt_manipulators_cpp_ros2/` | Apache License 2.0（株式会社アールティ） |
| `ros2_ws/src/boccia/boccia_game/web/vendor/roslib.min.js`（Web 画面と ROS をつなぐ roslib.js） | BSD License（Worcester Polytechnic Institute ほか。[roslib-LICENSE](ros2_ws/src/boccia/boccia_game/web/vendor/roslib-LICENSE)） |
| チームで作ったもの（`boccia/`、`crane_x7_rl/`、`mujoco/` のコードなど） | Apache License 2.0（[LICENSE](LICENSE)、各 `package.xml` にも記載） |
