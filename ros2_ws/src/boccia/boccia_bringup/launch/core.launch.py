"""どのモードでも共通のノード: 得点計算、試合進行、アーム動作.

dummy_l0 / dummy_l1 / real の各 launch から読み込まれる.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import IfElseSubstitution, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    bringup = get_package_share_directory('boccia_bringup')
    use_sim_time = LaunchConfiguration('use_sim_time')
    real = LaunchConfiguration('real')
    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('use_look', default_value='false'),
        DeclareLaunchArgument('real', default_value='false'),
        DeclareLaunchArgument('style_mode', default_value='auto',
                              description='投げ方: auto (状況で選ぶ) / rotate (順番に使う、発表用) / overhand / pendulum / sidearm'),
        DeclareLaunchArgument('strategy', default_value='rule',
                              description='試合の作戦: rule (ルール) / learned (MuJoCo で学習した作戦)'),
        DeclareLaunchArgument(
            'with_arm', default_value='true',
            description='false にするとアーム動作 (MoveIt) を起動しない (検出だけ試すとき)'),
        Node(package='boccia_game', executable='scorer_node', output='screen',
             parameters=[{'use_sim_time': use_sim_time}]),
        Node(package='boccia_game', executable='game_manager_node', output='screen',
             parameters=[{
                 'use_sim_time': use_sim_time,
                 'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                 'use_look': ParameterValue(LaunchConfiguration('use_look'), value_type=bool),
             }]),
        # ロボット vs 人の試合 (/boccia/start_match)
        Node(package='boccia_game', executable='match_node', output='screen',
             parameters=[{
                 'use_sim_time': use_sim_time,
                 'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                 'use_look': ParameterValue(LaunchConfiguration('use_look'), value_type=bool),
                 'strategy': LaunchConfiguration('strategy'),
                 'style_mode': LaunchConfiguration('style_mode'),
                 'throw_table': IfElseSubstitution(
                     real, 'throw_table_real.yaml', 'throw_table.yaml'),
                 'throw_roll': 0.45,      # 床に落ちてから止まるまでに転がる距離 [m] (Gazebo で 0.2〜0.7 m)
             }]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'manipulation.launch.py')),
            launch_arguments={'use_sim_time': use_sim_time, 'real': real}.items(),
            condition=IfCondition(LaunchConfiguration('with_arm')),
        ),
    ])
