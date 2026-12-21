# 取り込んでいる外部パッケージ

`ros2_ws/src` 以下の次のパッケージは、株式会社アールティ（rt-net）のリポジトリから取り込んだものです。
`crane_x7_ros` と `rt_manipulators_cpp_ros2` は `.git` なしでコピーし、Lyrical などに合わせて修正しています。
`crane_x7_description` は変更していないので、コピーせず **git のサブモジュール**にしています（下の表のコミットに固定。2026-12-21 から）。
各ディレクトリの `LICENSE` と著作権表示はそのまま残しています（削除・改変しないこと）。

| ディレクトリ | 元リポジトリ | ブランチ | コミット | ライセンス |
|---|---|---|---|---|
| `crane_x7_description` | https://github.com/rt-net/crane_x7_description | jazzy | `61865950f741f0d5a35e28eb0a7d2501cac86e7b` | **アールティ 非商用使用許諾規約** |
| `crane_x7_ros` | https://github.com/rt-net/crane_x7_ros | jazzy | `3761ab179dbcbd7432b28968340e2225978006de` | Apache License 2.0 |
| `rt_manipulators_cpp_ros2` | https://github.com/rt-net/rt_manipulators_cpp | ros2 | `537d5059fcda43ffc25379a36de1a8367244ddd4` | Apache License 2.0 |

`crane_x7_description`（CRANE-X7 の URDF・メッシュ）だけは Apache ではなく、アールティの非商用使用許諾規約です。
このリポジトリで規約の資料を配らないよう、サブモジュールにして、ファイルはアールティの公開リポジトリから各自が取得するようにしています。
このリポジトリでの扱いは [README.md の「ライセンス」](README.md#ライセンス) を参照してください。
`mujoco/models/crane_x7/` の MuJoCo モデルはこの URDF・メッシュから作ったものなので、同じ規約に従います。同じ理由で git には入れず、各自 `mujoco/tools/urdf_to_mjcf.py` で作ります。

## そのほかの外部のコード

- `ros2_ws/src/boccia/boccia_game/web/vendor/roslib.min.js`: [roslib.js](https://github.com/RobotWebTools/roslibjs)（BSD License）。試合の Web 画面が rosbridge 経由で ROS とやり取りするために、ビルド済みのファイルをそのまま置いている。ライセンス文は同じフォルダの `roslib-LICENSE`（削除しないこと）。

## ROS 2 Lyrical 向けの変更

公式は Jazzy 向けで Lyrical ブランチが無いため、`crane_x7_ros` に次の修正を入れています。
差分は [docs/patches/crane_x7_ros-lyrical.patch](docs/patches/crane_x7_ros-lyrical.patch) にあります。

- `ament_target_dependencies` の削除への対応（`target_link_libraries` に置き換え）
- ros2_control の `on_init(const HardwareInfo &)` → `on_init(const HardwareComponentInterfaceParams &)`
- VTK 9.5 で `JsonCpp::JsonCpp` が見つからない問題への対応（`find_package(jsoncpp)` を追加）
- message_filters のヘッダ名変更（`.h` → `.hpp`）と QoS 引数の必須化
- OpenCV 4.7 以降の aruco API 変更（`getPredefinedDictionary` の戻り値）
- Gazebo 用・実機用の launch で、spawner に `--param-file` でコントローラ設定を渡す（Lyrical ではこれが無いとアームとグリッパーのコントローラが起動しない）
- `crane_x7_with_table.launch.py` に `world` 引数を追加（boccia の、カメラ付きのワールドを使うため。Lyrical とは関係ない追加）
- `crane_x7_with_table.launch.py` に `gui_config` 引数を追加（boccia の `gazebo.launch.py clean_gui:=true` で、3D の画面だけの GUI 設定を渡すため。Lyrical とは関係ない追加。2026-12-20）

## glibc 2.42 以降（Ubuntu 26.04）向けの変更

`rt_manipulators_cpp_ros2` に次の修正を入れています。差分は [docs/patches/rt_manipulators-glibc-baudrate.patch](docs/patches/rt_manipulators-glibc-baudrate.patch) にあります。

- `hardware_communicator.cpp` の `Communicator::connect`: Dynamixel SDK がポートを開いたあとに、`termios2` で速度を設定し直す。
  - SDK は `B3000000` などを `c_cflag` のビットとして使うが、glibc 2.42 以降ではこの定数が速度の数字そのものになり、SDK の設定する速度とパリティがでたらめになる。
  - 症状は、全部のモーターで `There is no status packet!`。FTDI の変換器は前の速度を覚えているので、ほかのプログラムが正しい速度を残していると、たまたま通る。
  - 公式の Dynamixel SDK（`ros-lyrical-dynamixel-sdk`）が直ったら、この修正は要らなくなる。

## upstream を更新したいとき

1. 元リポジトリを別の場所に clone し、更新したいコミットを checkout する
2. このリポジトリの該当ディレクトリを中身ごと置き換える（`.git` はコピーしない）
3. `crane_x7_ros` の場合は `cd ros2_ws/src/crane_x7_ros && git apply ../../../docs/patches/crane_x7_ros-lyrical.patch` を試し、当たらない部分は手で直す
   （`rt_manipulators_cpp_ros2` の場合は `docs/patches/rt_manipulators-glibc-baudrate.patch` を同じように当てる）
4. 上の表のコミットを更新する

`crane_x7_description`（サブモジュール）を更新するときは、次のようにします。

```bash
cd ros2_ws/src/crane_x7_description
git fetch && git checkout <新しいコミット>
cd ../../..
git add ros2_ws/src/crane_x7_description   # サブモジュールの指すコミットが変わる
```
