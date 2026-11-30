"""Gazebo 上で CRANE-X7 とボールを出し、試合進行・得点計算・アーム動作まで起動する.

  ros2 launch boccia_bringup gazebo.launch.py
  ros2 launch boccia_bringup gazebo.launch.py scenario:=/path/to/scenario.yaml
  ros2 launch boccia_bringup gazebo.launch.py camera:=true     # 固定カメラの画像からボールを検出する

起動したら、別のターミナルから 1 球ずつ動かせる (README の「Gazebo で動かす」を参照):
  ros2 service call /boccia/play_once std_srvs/srv/Trigger
  ros2 topic echo /boccia/score

構成:
  ワールドを court.yaml と camera_extrinsics.yaml から作る (boccia_sim/world.py. コートと、camera:=true なら固定カメラ)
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

import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from boccia_sim.world import make_world

CAMERA_TOPIC = 'boccia_camera'   # Gazebo の中のカメラのトピック (world.py)


def launch_setup(context):
    bringup = get_package_share_directory('boccia_bringup')
    court_config = os.path.join(bringup, 'config', 'court.yaml')
    with open(court_config) as f:
        court = yaml.safe_load(f)
    with open(os.path.join(bringup, 'config', 'camera_extrinsics.yaml')) as f:
        extrinsics = yaml.safe_load(f)
    use_camera = LaunchConfiguration('camera').perform(context).lower() == 'true'

    world = os.path.join(tempfile.gettempdir(), f'boccia_world_{os.getpid()}.sdf')
    with open(world, 'w') as f:
        f.write(make_world(court, extrinsics, camera=use_camera, camera_topic=CAMERA_TOPIC, rate=5.0))

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('crane_x7_gazebo'), 'launch', 'crane_x7_with_table.launch.py')),
        launch_arguments={'world': world}.items())
    spawner = Node(
        package='boccia_sim', executable='gazebo_ball_spawner', output='screen',
        parameters=[{'scenario': LaunchConfiguration('scenario'), 'court_config': court_config,
                     'remove_models': ['']}])   # このワールドには木のブロックが無い
    ball_publisher = Node(
        package='boccia_sim', executable='gazebo_ball_publisher', output='screen',
        parameters=[{'court_config': court_config, 'use_sim_time': True,
                     'topic': '/boccia/balls_truth' if use_camera else '/boccia/balls'}])
    core = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'core.launch.py')),
        launch_arguments={'use_sim_time': 'true'}.items())
    # 人の代わりにボールを置く (ロボット vs 人の試合を試すとき. match_gui の図をクリック)
    human = Node(
        package='boccia_sim', executable='gazebo_human_thrower', output='screen',
        parameters=[{'court_config': court_config}])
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
        OpaqueFunction(function=launch_setup),
    ])
