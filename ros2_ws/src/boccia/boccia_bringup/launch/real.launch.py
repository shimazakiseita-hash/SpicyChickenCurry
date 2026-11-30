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
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    bringup = get_package_share_directory('boccia_bringup')
    perception = get_package_share_directory('boccia_perception')
    return LaunchDescription([
        DeclareLaunchArgument('with_arm', default_value='true'),
        DeclareLaunchArgument('fixed_camera', default_value='false'),
        # 手首のカメラ: 試合で 1 球ごとにアームが見に行く
        DeclareLaunchArgument('use_look', default_value='true'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'camera.launch.py')),
            condition=IfCondition(LaunchConfiguration('fixed_camera'))),
        Node(package='boccia_perception', executable='ball_detector_node', name='ball_detector',
             output='screen',
             parameters=[os.path.join(perception, 'config', 'ball_detector.yaml'),
                         {'court_config': os.path.join(bringup, 'config', 'court.yaml')}]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'core.launch.py')),
            launch_arguments={'with_arm': LaunchConfiguration('with_arm'),
                              'use_look': LaunchConfiguration('use_look'),
                              'real': 'true'}.items()),
    ])
