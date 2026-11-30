"""試合の操作と状態を表示するウィンドウ (match_gui) を起動する.

  ros2 launch boccia_bringup match_gui.launch.py               # 実機 (手首のカメラ)
  ros2 launch boccia_bringup match_gui.launch.py use_look:=false use_sim_time:=true   # Gazebo

VS Code (snap 版) のターミナルからだとウィンドウが開かないことがあるので、普通のターミナルで起動する.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    bringup = get_package_share_directory('boccia_bringup')
    return LaunchDescription([
        DeclareLaunchArgument('use_look', default_value='true'),
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        Node(package='boccia_game', executable='match_gui', output='screen',
             parameters=[{'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                          'use_look': ParameterValue(LaunchConfiguration('use_look'), value_type=bool),
                          'use_sim_time': ParameterValue(LaunchConfiguration('use_sim_time'),
                                                         value_type=bool)}]),
    ])
