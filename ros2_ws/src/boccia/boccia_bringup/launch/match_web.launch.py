"""ブラウザで試合を見るためのノードを起動する."""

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
        DeclareLaunchArgument('port', default_value='8080'),
        Node(package='rosbridge_server', executable='rosbridge_websocket', output='screen',
             parameters=[{'port': 9090,
                          'use_sim_time': ParameterValue(LaunchConfiguration('use_sim_time'),
                                                         value_type=bool)}]),
        Node(package='boccia_game', executable='match_web', output='screen',
             parameters=[{'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                          'port': ParameterValue(LaunchConfiguration('port'), value_type=int),
                          'use_look': ParameterValue(LaunchConfiguration('use_look'), value_type=bool),
                          'use_sim_time': ParameterValue(LaunchConfiguration('use_sim_time'),
                                                         value_type=bool)}]),
    ])
