# Gazebo ワールド（L2）

ワールドファイルはここには置かず、起動のたびに `boccia_sim/world.py` が作ります
（`gazebo.launch.py` が一時ファイルに書き出して、`crane_x7_with_table.launch.py` の `world` 引数に渡す）。
`court.yaml`（コート）と `camera_extrinsics.yaml`（カメラの位置）から作るので、設定を変えても Gazebo の中と食い違いません。

中身:

- `crane_x7_gazebo` の `table.sdf` と同じ台・地面・太陽（木のブロックは無い）
- コート（台の上に貼った緑の薄い板。見た目だけで、当たり判定は無い）
- `camera:=true` のとき: 固定カメラ（RGB-D、640x480、D435 のカラーと同じ画角）と、カメラを動かすための Sensors system
- ボールはワールドに入れず、`gazebo_ball_spawner` が後から置く（置き直しができるように）

カメラの画像は `ros_gz_bridge` で RealSense と同じトピック名（`/camera/color/image_raw` など）に流します。
深度画像は Gazebo では 32FC1（m）、RealSense では 16UC1（mm）で、`ball_detector` はどちらも読めます。
