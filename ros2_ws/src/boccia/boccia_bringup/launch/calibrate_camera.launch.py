"""固定カメラの位置合わせ (キャリブレーション). 求めた値を表示して止まる.

  ros2 launch boccia_bringup calibrate_camera.launch.py               # 実機の RealSense で
  ros2 launch boccia_bringup calibrate_camera.launch.py sim:=true     # 合成画像で試す
  ros2 launch boccia_bringup calibrate_camera.launch.py output:=/tmp/camera_extrinsics.yaml

sim:=true のときは、合成カメラが camera_extrinsics.yaml の位置からマーカーを撮るので、
その値がそのまま求まれば正常.
マーカーの種類・大きさ・置いた位置は config/calibration_marker.yaml.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, Shutdown
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    bringup = get_package_share_directory('boccia_bringup')
    sim = get_package_share_directory('boccia_sim')
    marker_config = os.path.join(bringup, 'config', 'calibration_marker.yaml')
    use_sim = LaunchConfiguration('sim')
    return LaunchDescription([
        DeclareLaunchArgument('sim', default_value='false'),
        DeclareLaunchArgument('frames', default_value='30'),
        DeclareLaunchArgument('output', default_value=''),
        # 実機: RealSense (+ 今の camera_extrinsics.yaml の TF. 計算には使わない)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'camera.launch.py')),
            condition=UnlessCondition(use_sim)),
        # 合成画像: camera_extrinsics.yaml の位置にカメラがあるとして、マーカーを描く
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'camera_tf.launch.py')),
            condition=IfCondition(use_sim)),
        Node(package='boccia_sim', executable='synthetic_camera_node', output='screen',
             condition=IfCondition(use_sim),
             parameters=[{'scenario': os.path.join(sim, 'config', 'scenario_default.yaml'),
                          'court_config': os.path.join(bringup, 'config', 'court.yaml'),
                          'marker_config': marker_config}]),
        Node(package='boccia_perception', executable='calibrate_camera', output='screen',
             on_exit=Shutdown(),   # 求まったら全部止める
             parameters=[{'marker_config': marker_config,
                          'frames': LaunchConfiguration('frames'),
                          'output': LaunchConfiguration('output')}]),
    ])
