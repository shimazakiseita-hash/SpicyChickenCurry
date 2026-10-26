"""【L2】Gazebo のワールド (.sdf) を、court.yaml と camera_extrinsics.yaml から作る.

crane_x7_gazebo の table.sdf と同じ台・地面・太陽に、次のものを足す:
  - Sensors system (カメラを動かすのに必要. table.sdf には入っていない)
  - コート (台の上に貼った緑の薄い板. 見た目だけで、当たり判定はない)
  - 固定カメラ (RGB-D. RealSense D435 のカラー 640x480 と同じ画角・解像度)
コートとカメラの位置は設定ファイルから計算するので、設定を変えても Gazebo の中と必ず一致する.

座標: Gazebo の world と base_link は向きが同じで、base_link が world の (0, 0, base_z) にある
(crane_x7_with_table.launch.py が CRANE-X7 を z = 1.015 に出すため).

カメラの画像のトピック (gz): <camera_topic>/image, /depth_image, /camera_info
(gazebo.launch.py が ros_gz_bridge で RealSense と同じ ROS のトピック名に流す).
"""

import math

# render.py の COURT_COLOR (BGR 70, 130, 70) と同じ緑 (RGB 0〜1)
COURT_RGBA = '0.27 0.51 0.27 1'

WORLD = """<?xml version="1.0" ?>
<sdf version="1.9">
  <world name="default">
    <physics name="1ms" type="ignored">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1.0</real_time_factor>
    </physics>
    <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
    <plugin filename="gz-sim-user-commands-system" name="gz::sim::systems::UserCommands"/>
    <plugin filename="gz-sim-scene-broadcaster-system" name="gz::sim::systems::SceneBroadcaster"/>
    <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
      <render_engine>ogre2</render_engine>
    </plugin>

    <include><uri>https://fuel.gazebosim.org/1.0/OpenRobotics/models/Sun</uri></include>
    <include><uri>https://fuel.gazebosim.org/1.0/OpenRobotics/models/Ground%20Plane</uri></include>
    <include>
      <uri>https://fuel.gazebosim.org/1.0/OpenRobotics/models/Table</uri>
      <pose>0.29 0 0 0 0 1.5708</pose>
    </include>

    <model name="boccia_court">
      <static>true</static>
      <pose>{court_x} {court_y} {court_z} 0 0 0</pose>
      <link name="link">
        <visual name="visual">
          <geometry><box><size>{court_length} {court_width} 0.0004</size></box></geometry>
          <material><ambient>{court_rgba}</ambient><diffuse>{court_rgba}</diffuse></material>
        </visual>
      </link>
    </model>

{camera}
  </world>
</sdf>
"""

CAMERA = """    <model name="boccia_camera">
      <static>true</static>
      <pose>{cam_x} {cam_y} {cam_z} {cam_roll} {cam_pitch} {cam_yaw}</pose>
      <link name="link">
        <sensor name="rgbd" type="rgbd_camera">
          <topic>{camera_topic}</topic>
          <gz_frame_id>camera_color_optical_frame</gz_frame_id>
          <update_rate>{rate}</update_rate>
          <always_on>true</always_on>
          <camera>
            <horizontal_fov>{hfov}</horizontal_fov>
            <image><width>{width}</width><height>{height}</height><format>R8G8B8</format></image>
            <clip><near>0.1</near><far>5.0</far></clip>
            <depth_camera><clip><near>0.1</near><far>5.0</far></clip></depth_camera>
          </camera>
        </sensor>
      </link>
    </model>
"""


def make_world(court: dict, extrinsics: dict, base_z: float = 1.015, width: int = 640,
               height: int = 480, fx: float = 615.0, rate: float = 10.0,
               camera_topic: str = 'boccia_camera', camera: bool = True) -> str:
    """ワールドの SDF (文字列).

    court:      court.yaml の中身
    extrinsics: camera_extrinsics.yaml の中身 (base_link → camera_link)
    camera:     False ならカメラを置かない (カメラの描画は重いので、使わないときは外す)
    fx:         焦点距離 [画素]. 横の画角は 2 atan(width / 2 / fx) (D435 のカラー 640x480 は約 615)
    Gazebo のカメラは link の +x を向き、画像の上が link の +z. RealSense の camera_link と同じ決まりなので、
    camera_link の位置・向きをそのままカメラの link に使える.
    """
    c = court['court']
    t, r = extrinsics['translation'], extrinsics['rotation_rpy']
    camera_sdf = CAMERA.format(
        cam_x=t['x'], cam_y=t['y'], cam_z=base_z + t['z'],
        cam_roll=r['roll'], cam_pitch=r['pitch'], cam_yaw=r['yaw'],
        camera_topic=camera_topic, rate=rate, width=width, height=height,
        hfov=2 * math.atan(width / 2 / fx)) if camera else ''
    return WORLD.format(
        court_x=c['origin']['x'] + c['length'] / 2, court_y=c['origin']['y'] + c['width'] / 2,
        court_z=base_z + c['surface_z'] + 0.0002,   # 台の面と重なってちらつかないよう、少し浮かせる
        court_length=c['length'], court_width=c['width'], court_rgba=COURT_RGBA, camera=camera_sdf)
