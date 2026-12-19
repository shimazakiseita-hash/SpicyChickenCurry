"""実機でボールの検出・得点・試合進行・アーム動作を動かす.

アームと手首の RealSense は、別に起動しておくこと:
  ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0

  ros2 launch boccia_bringup real.launch.py

カメラをコートの上に固定する場合は、fixed_camera:=true (camera.launch.py も起動する).
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    bringup = get_package_share_directory('boccia_bringup')
    perception = get_package_share_directory('boccia_perception')
    fake = PythonExpression(["'", LaunchConfiguration('fake_scene'), "' != ''"])
    return LaunchDescription([
        DeclareLaunchArgument('with_arm', default_value='true'),
        DeclareLaunchArgument('fixed_camera', default_value='false'),
        # 手首のカメラ: 試合で 1 球ごとにアームが見に行く
        DeclareLaunchArgument('use_look', default_value='true'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'camera.launch.py')),
            condition=IfCondition(LaunchConfiguration('fixed_camera'))),
        # fake_scene:=<シナリオの yaml> を渡すと、カメラの検出の代わりに、そのファイルのボール位置を /boccia/balls に流す
        # (カメラを使わずに、投げる・試合の流れだけを確かめるとき. use_look:=false と一緒に使う)
        DeclareLaunchArgument('fake_scene', default_value=''),
        Node(package='boccia_sim', executable='fake_ball_publisher', output='screen',
             parameters=[{'scenario': LaunchConfiguration('fake_scene'),
                          'court_config': os.path.join(bringup, 'config', 'court.yaml')}],
             condition=IfCondition(fake)),
        Node(package='boccia_perception', executable='ball_detector_node', name='ball_detector',
             condition=UnlessCondition(fake),
             output='screen',
             parameters=[os.path.join(perception, 'config', 'ball_detector.yaml'),
                         {'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                          # 実機の手首のカメラは、URDF の想定に対して上下逆さま (光軸のまわりに 180 度) に付いている
                          # (2026-12-19、位置の分かったボール 3 個で確かめた)
                          'camera_roll_correction_deg': 180.0}]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'core.launch.py')),
            launch_arguments={'with_arm': LaunchConfiguration('with_arm'),
                              'use_look': LaunchConfiguration('use_look'),
                              'real': 'true'}.items()),
    ])
