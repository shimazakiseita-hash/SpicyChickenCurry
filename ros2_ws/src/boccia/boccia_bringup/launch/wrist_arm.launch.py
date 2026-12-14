"""実機の CRANE-X7 と、手首の RealSense D415 を起動する.

  ros2 launch boccia_bringup wrist_arm.launch.py port_name:=/dev/ttyUSB0

crane_x7_examples の demo.launch.py を use_d435:=true で起動したときとほぼ同じだが、次が違う.
  - demo.launch.py は D435 しか探さないので、手首の D415 を開けない. ここでは D415 を探す
  - 画像を 640x480 にして、重い点群は作らない (ボールの検出に要らない)

TF: base_link → camera_link は URDF (use_d435:=true の公式マウンタの位置) から、
    camera_link → camera_color_optical_frame は RealSense のドライバが出す.
    固定カメラ用の camera_tf.launch.py は使わない (camera_link が 2 重になるため).
"""

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    rviz_config = (get_package_share_directory('crane_x7_moveit_config')
                   + '/config/moveit.rviz')
    move_group = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        [get_package_share_directory('crane_x7_moveit_config'), '/launch/run_move_group.launch.py']))
    control = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        [get_package_share_directory('crane_x7_control'), '/launch/crane_x7_control.launch.py']))
    realsense = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [get_package_share_directory('realsense2_camera'), '/launch/rs_launch.py']),
        launch_arguments={
            'camera_namespace': '',
            'camera_name': 'camera',
            'device_type': LaunchConfiguration('camera'),
            'align_depth.enable': 'true',
            'rgb_camera.color_profile': '640,480,30',
            'depth_module.depth_profile': '640,480,30',
        }.items())
    return LaunchDescription([
        # URDF に手首のカメラを入れる (crane_x7_control と move_group がこの名前の引数を読む)
        DeclareLaunchArgument('use_d435', default_value='true'),
        # 手首に付けた RealSense の種類 (rs_launch.py の device_type). D435 を付けたときは camera:=d435
        DeclareLaunchArgument('camera', default_value='d415'),
        DeclareLaunchArgument('rviz_config', default_value=rviz_config),
        move_group, control, realsense,
    ])
