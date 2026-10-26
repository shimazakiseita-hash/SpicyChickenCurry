"""固定カメラの位置合わせ (キャリブレーション) をするノード.

台の上に AR マーカーを置いた状態でカメラの画像を何枚か撮り、base_link から見た camera_link の
位置・向きを求めて、camera_extrinsics.yaml に書く値を表示する (終わったら自分で止まる).

  ros2 launch boccia_bringup calibrate_camera.launch.py

入力:  color_topic / camera_info_topic
パラメータ:
  marker_config: calibration_marker.yaml のパス (マーカーの種類・大きさ・置いた位置. launch ファイルから渡す)
  frames:        何枚の画像で求めて平均するか
  output:        書き出す yaml のパス. 空なら表示するだけ
計算の中身は calibration.py.
"""

import numpy as np
import rclpy
from cv_bridge import CvBridge
from message_filters import ApproximateTimeSynchronizer, Subscriber
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo, Image

from boccia_perception import calibration

EXTRINSICS_TEMPLATE = """\
# 固定カメラ (RealSense D435) の取り付け位置
#
# base_link から camera_link (RealSense の本体の座標系) への変換。
# camera.launch.py が static_transform_publisher でこの値を TF に流す。
# camera_link より先 (camera_color_optical_frame など) は realsense2_camera が流す。
#
# calibrate_camera で AR マーカー {used} 枚・画像 {frames} 枚から求めた値
# (写し直したときのずれ {error:.2f} 画素)。カメラを動かしたら、もう一度求め直すこと (README 参照)。

parent_frame: base_link
child_frame: camera_link
translation: {{x: {x:.4f}, y: {y:.4f}, z: {z:.4f}}}
rotation_rpy: {{roll: {roll:.4f}, pitch: {pitch:.4f}, yaw: {yaw:.4f}}}   # [rad]
"""


class CalibrateCameraNode(Node):

    def __init__(self):
        super().__init__('calibrate_camera')
        self.declare_parameter('color_topic', '/camera/color/image_raw')
        self.declare_parameter('camera_info_topic', '/camera/color/camera_info')
        self.declare_parameter('marker_config', '')
        self.declare_parameter('frames', 30)
        self.declare_parameter('output', '')

        marker_config = self.get_parameter('marker_config').value
        if not marker_config:
            raise RuntimeError('marker_config パラメータに calibration_marker.yaml のパスを指定してください')
        self.dictionary, self.marker_size, self.markers = calibration.load_marker_config(marker_config)
        self.frames = self.get_parameter('frames').value
        self.poses, self.errors, self.used = [], [], 0
        self.done = False

        self.bridge = CvBridge()
        subs = [Subscriber(self, Image, self.get_parameter('color_topic').value),
                Subscriber(self, CameraInfo, self.get_parameter('camera_info_topic').value)]
        self.sync = ApproximateTimeSynchronizer(subs, queue_size=10, slop=0.05)
        self.sync.registerCallback(self.on_image)
        self.get_logger().info(
            f'マーカー {sorted(self.markers)} を探します (一辺 {self.marker_size * 100:.1f} cm, '
            f'画像 {self.frames} 枚)')

    def on_image(self, color_msg: Image, info_msg: CameraInfo):
        if self.done:
            return
        color = self.bridge.imgmsg_to_cv2(color_msg, 'bgr8')
        camera_matrix = np.array(info_msg.k, float).reshape(3, 3)
        dist_coeffs = np.array(info_msg.d, float)
        found = calibration.find_markers(color, self.dictionary)
        base_from_optical, used = calibration.solve_camera(
            found, self.markers, self.marker_size, camera_matrix, dist_coeffs)
        if base_from_optical is None:
            self.get_logger().warning(
                f'使えるマーカーが {used} 枚しか見つかりません (2 枚以上必要). '
                f'見つかった番号: {sorted(found)}', throttle_duration_sec=2.0)
            return
        self.errors.append(calibration.reprojection_error(
            found, self.markers, self.marker_size, base_from_optical, camera_matrix, dist_coeffs))
        self.poses.append(calibration.camera_link_from_optical_pose(base_from_optical))
        self.used = max(self.used, used)
        if len(self.poses) >= self.frames:
            self.finish()

    def finish(self):
        self.done = True
        pose = calibration.average_poses(self.poses)
        (x, y, z), (roll, pitch, yaw) = calibration.to_xyz_rpy(pose)
        spread = np.std([p[:3, 3] for p in self.poses], axis=0).max()
        error = float(np.mean(self.errors))
        text = EXTRINSICS_TEMPLATE.format(used=self.used, frames=len(self.poses), error=error,
                                          x=x, y=y, z=z, roll=roll, pitch=pitch, yaw=yaw)
        self.get_logger().info(
            f'求まりました: 写し直したときのずれ {error:.2f} 画素, 画像ごとのばらつき {spread * 1000:.1f} mm\n{text}')
        if error > 2.0:
            self.get_logger().warning(
                'ずれが大きいです. calibration_marker.yaml のマーカーの位置・向き・size が実物と合っているか確認してください')
        output = self.get_parameter('output').value
        if output:
            with open(output, 'w') as f:
                f.write(text)
            self.get_logger().info(f'{output} に書き出しました')
        else:
            self.get_logger().info('上の内容を boccia_bringup/config/camera_extrinsics.yaml に書き写してください')


def main():
    rclpy.init()
    node = CalibrateCameraNode()
    try:
        while rclpy.ok() and not node.done:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
