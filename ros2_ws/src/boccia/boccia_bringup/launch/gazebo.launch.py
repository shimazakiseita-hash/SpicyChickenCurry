"""Gazebo 上で CRANE-X7 とボールを出し、試合進行・得点計算・アーム動作まで起動する.

  ros2 launch boccia_bringup gazebo.launch.py
  ros2 launch boccia_bringup gazebo.launch.py scenario:=/path/to/scenario.yaml
  ros2 launch boccia_bringup gazebo.launch.py camera:=true     # 固定カメラの画像からボールを検出する

起動したら、別のターミナルから 1 球ずつ動かせる (README の「Gazebo で動かす」を参照):
  ros2 service call /boccia/play_once std_srvs/srv/Trigger
  ros2 topic echo /boccia/score

構成:
  机と床のワールドに、court.yaml と camera_extrinsics.yaml からコートと固定カメラを足す
  → crane_x7_gazebo の crane_x7_with_table.launch.py (Gazebo + コントローラ + MoveIt + RViz) をそのワールドで起動
  → 起動を待ってから gazebo_ball_spawner でボールを置く
  → ボールの位置:
       camera:=false  gazebo_ball_publisher が Gazebo の中のボールの本当の位置を /boccia/balls に出す (カメラの代わり)
       camera:=true   Gazebo の RGB-D カメラの画像を RealSense と同じトピック名に流し、ball_detector が /boccia/balls を出す.
                      本当の位置は /boccia/balls_truth に出す (検出の誤差を見るため)
  → core.launch.py (得点計算・試合進行・アーム動作、use_sim_time:=true)
  → camera:=true なら、さらに 15 秒待ってからカメラの画像を流す (下のコメント参照)
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from boccia_sim.world import make_world

# crane_x7_with_table.launch.py がロボットを置く高さ [m]
BASE_Z_IN_GAZEBO = 1.015
CAMERA_TOPIC = 'boccia_camera'   # Gazebo の中のカメラのトピック (world.py)

# 根元の後ろ 0.25 m から前 1.55 m、左右に 0.85 m. 台の上面と摩擦は元の台と同じ.
WIDE_TABLE = """<model name="boccia_wide_table">
  <static>true</static>
  <pose>0.65 0 1.0 0 0 0</pose>
  <link name="top">
    <collision name="surface">
      <geometry><box><size>1.80 1.70 0.03</size></box></geometry>
      <surface><friction><ode><mu>0.6</mu><mu2>0.6</mu2></ode></friction></surface>
    </collision>
    <visual name="surface">
      <geometry><box><size>1.80 1.70 0.03</size></box></geometry>
      <material><ambient>0.65 0.50 0.34 1</ambient><diffuse>0.65 0.50 0.34 1</diffuse></material>
    </visual>
  </link>
</model>"""


def make_wide_world(sdf):
    """コートとカメラをそのまま残し、台だけ広い一枚板に置き換える."""
    root = ET.fromstring(sdf)
    world = root.find('world')
    table = next(include for include in world.findall('include')
                 if include.findtext('uri').strip().endswith('/models/Table'))
    world.remove(table)
    world.append(ET.fromstring(WIDE_TABLE))
    return ET.tostring(root, encoding='unicode', xml_declaration=True)


def launch_setup(context):
    bringup = get_package_share_directory('boccia_bringup')
    court_config = os.path.join(bringup, 'config', 'court.yaml')
    with open(court_config) as f:
        court = yaml.safe_load(f)
    with open(os.path.join(bringup, 'config', 'camera_extrinsics.yaml')) as f:
        extrinsics = yaml.safe_load(f)
    use_camera = LaunchConfiguration('camera').perform(context).lower() == 'true'

    world = os.path.join(tempfile.gettempdir(), f'boccia_world_{os.getpid()}.sdf')
    sdf = make_world(court, extrinsics, base_z=BASE_Z_IN_GAZEBO, camera=use_camera,
                     camera_topic=CAMERA_TOPIC, rate=5.0)
    wide_table = LaunchConfiguration('wide_table').perform(context).lower()
    if wide_table == 'auto':
        root = ET.parse(os.path.join(bringup, 'launch', 'table_and_floor.sdf')).getroot()
        root.find('world').extend(ET.fromstring(sdf).findall('world/model'))
        sdf = ET.tostring(root, encoding='unicode', xml_declaration=True)
    elif wide_table == 'true':
        sdf = make_wide_world(sdf)
    with open(world, 'w') as f:
        f.write(sdf)

    if LaunchConfiguration('clean_gui').perform(context).lower() == 'true':
        gui_config = os.path.join(bringup, 'launch', 'gui_clean.config')   # 録画用: 3D の画面だけ
    else:
        gui_config = os.path.join(get_package_share_directory('crane_x7_gazebo'), 'gui', 'gui.config')
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('crane_x7_gazebo'), 'launch', 'crane_x7_with_table.launch.py')),
        launch_arguments={'world': world, 'gui_config': gui_config}.items())
    spawner = Node(
        package='boccia_sim', executable='gazebo_ball_spawner', output='screen',
        parameters=[{'scenario': LaunchConfiguration('scenario'), 'court_config': court_config,
                     'base_z_in_gazebo': BASE_Z_IN_GAZEBO,
                     'remove_models': ['']}])   # このワールドには木のブロックが無い
    ball_publisher = Node(
        package='boccia_sim', executable='gazebo_ball_publisher', output='screen',
        parameters=[{'court_config': court_config, 'use_sim_time': True,
                     'base_z_in_gazebo': BASE_Z_IN_GAZEBO,
                     'topic': '/boccia/balls_truth' if use_camera else '/boccia/balls'}])
    core = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'core.launch.py')),
        launch_arguments={'use_sim_time': 'true'}.items())
    # 人の代わりにボールを置く (ロボット vs 人の試合を試すとき. match_gui の図をクリック)
    human = Node(
        package='boccia_sim', executable='gazebo_human_thrower', output='screen',
        parameters=[{'court_config': court_config, 'base_z_in_gazebo': BASE_Z_IN_GAZEBO}])
    later = [spawner, ball_publisher, core, human]
    camera_nodes = []

    if use_camera:
        perception = get_package_share_directory('boccia_perception')
        camera_nodes += [
            # Gazebo のカメラ → RealSense と同じ ROS のトピック名
            Node(package='ros_gz_bridge', executable='parameter_bridge', name='camera_bridge',
                 output='screen',
                 arguments=[f'/{CAMERA_TOPIC}/image@sensor_msgs/msg/Image[gz.msgs.Image',
                            f'/{CAMERA_TOPIC}/depth_image@sensor_msgs/msg/Image[gz.msgs.Image',
                            f'/{CAMERA_TOPIC}/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo'],
                 remappings=[(f'/{CAMERA_TOPIC}/image', '/camera/color/image_raw'),
                             (f'/{CAMERA_TOPIC}/depth_image', '/camera/aligned_depth_to_color/image_raw'),
                             (f'/{CAMERA_TOPIC}/camera_info', '/camera/color/camera_info')],
                 parameters=[{'use_sim_time': True}]),
            # base_link → camera_link (camera_extrinsics.yaml)
            IncludeLaunchDescription(PythonLaunchDescriptionSource(
                os.path.join(bringup, 'launch', 'camera_tf.launch.py'))),
            # camera_link → camera_color_optical_frame (実機では realsense2_camera が出す)
            Node(package='tf2_ros', executable='static_transform_publisher', name='camera_optical_tf',
                 arguments=['--qx', '-0.5', '--qy', '0.5', '--qz', '-0.5', '--qw', '0.5',
                            '--frame-id', 'camera_link', '--child-frame-id', 'camera_color_optical_frame']),
            Node(package='boccia_perception', executable='ball_detector_node', name='ball_detector',
                 output='screen',
                 parameters=[os.path.join(perception, 'config', 'ball_detector.yaml'),
                             {'court_config': court_config, 'use_sim_time': True}]),
        ]
    # カメラの画像 (カラーと深度で毎秒 10 MB ほど) は、ほかのノードが全部起動して互いを見つけ終わってから流す.
    # 起動中に流すと、ノードどうしが互いを見つけるための通信が取りこぼされ、MoveIt がグリッパーの
    # コントローラを最後まで見つけられないことがあった (「Action client not connected」)
    delay = float(LaunchConfiguration('startup_delay').perform(context))
    return [gazebo, TimerAction(period=delay, actions=later),
            TimerAction(period=delay + 15.0, actions=camera_nodes)]


def generate_launch_description():
    sim = get_package_share_directory('boccia_sim')
    return LaunchDescription([
        DeclareLaunchArgument(
            'scenario', default_value=os.path.join(sim, 'config', 'scenario_default.yaml')),
        DeclareLaunchArgument(
            'startup_delay', default_value='15.0',
            description='Gazebo とコントローラの起動を待つ時間 [s] (遅い PC では増やす)'),
        DeclareLaunchArgument(
            'camera', default_value='false',
            description='true: Gazebo の固定カメラの画像からボールを検出する / false: 本当の位置を使う'),
        DeclareLaunchArgument(
            'wide_table', default_value='auto', choices=['auto', 'true', 'false'],
            description='auto: 机と床 / true: 転がし用の広い台 / false: 元の台'),
        DeclareLaunchArgument(
            'clean_gui', default_value='false',
            description='true: 録画・発表用に Gazebo の 3D の画面だけを出す (パネルやボタンを隠す)'),
        OpaqueFunction(function=launch_setup),
    ])
