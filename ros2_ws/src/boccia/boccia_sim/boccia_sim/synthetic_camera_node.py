"""【L1】シナリオのボール位置から、RealSense と同じ形式のカメラ画像を作って出すノード.

RealSense の実機が無くても、ball_detector_node を含めたパイプライン全体を動かせる.
ボールの本当の位置が分かっているので、検出の誤差を測ることもできる.

出力 (RealSense を camera_namespace:='' camera_name:=camera で起動したときと同じ名前):
  /camera/color/image_raw                   (bgr8, 640x480)
  /camera/aligned_depth_to_color/image_raw  (16UC1, 単位 mm)
  /camera/color/camera_info
フレーム: camera_color_optical_frame.
  camera_link → camera_color_optical_frame の TF は (RealSense の代わりに) このノードが出す.
  base_link → camera_link は camera_tf.launch.py (camera_extrinsics.yaml) が出す.

パラメータ:
  scenario:      シナリオファイルのパス (ボールの位置)
  court_config:  court.yaml のパス (ボールの直径、コートの範囲、台の高さ)
  rate:          出力する周期 [Hz]
  width, height, fx, fy, cx, cy: カメラの内部パラメータ (D435 のカラー 640x480 の代表値)
  depth_noise_std, color_noise_std: 深度 [m] と色に加えるノイズの標準偏差
  marker_config: calibration_marker.yaml のパス. 指定すると台の上に AR マーカーも描く
                 (カメラの位置合わせ calibrate_camera を試すため. 空なら描かない)

アームは描かない (画像にはボールと台・コート (と AR マーカー) だけが写る).
"""

import cv2
import numpy as np
import rclpy
import yaml
from cv_bridge import CvBridge
from geometry_msgs.msg import TransformStamped
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, Image
from tf2_ros import Buffer, StaticTransformBroadcaster, TransformException, TransformListener

from boccia_sim.render import CAMERA_LINK_FROM_OPTICAL_QUAT, Camera, RenderBall, RenderMarker, render

OPTICAL_FRAME = 'camera_color_optical_frame'


def transform_to_matrix(tf) -> np.ndarray:
    q, t = tf.transform.rotation, tf.transform.translation
    x, y, z, w = q.x, q.y, q.z, q.w
    m = np.eye(4)
    m[:3, :3] = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                 [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                 [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    m[:3, 3] = [t.x, t.y, t.z]
    return m


def load_markers(path: str) -> list[RenderMarker]:
    """calibration_marker.yaml のマーカーを、描くための形にする (白い余白は一辺の 1/4 ずつ)."""
    with open(path) as f:
        cfg = yaml.safe_load(f)
    dictionary = cv2.aruco.getPredefinedDictionary(getattr(cv2.aruco, cfg['dictionary']))
    marker_px, margin_px = 200, 50
    markers = []
    for m in cfg['markers']:
        image = cv2.aruco.generateImageMarker(dictionary, m['id'], marker_px)
        image = cv2.copyMakeBorder(image, margin_px, margin_px, margin_px, margin_px,
                                   cv2.BORDER_CONSTANT, value=255)
        total = cfg['size'] * (marker_px + 2 * margin_px) / marker_px
        markers.append(RenderMarker(image, (m['x'], m['y']), total, m.get('yaw', 0.0)))
    return markers


class SyntheticCameraNode(Node):

    def __init__(self):
        super().__init__('synthetic_camera')
        for name, default in [
            ('scenario', ''), ('court_config', ''), ('rate', 10.0),
            ('width', 640), ('height', 480),
            ('fx', 615.0), ('fy', 615.0), ('cx', 320.0), ('cy', 240.0),
            ('depth_noise_std', 0.002), ('color_noise_std', 3.0), ('marker_config', ''),
        ]:
            self.declare_parameter(name, default)
        scenario_path = self.get_parameter('scenario').value
        court_path = self.get_parameter('court_config').value
        if not scenario_path or not court_path:
            raise RuntimeError('scenario と court_config パラメータにファイルのパスを指定してください')
        with open(scenario_path) as f:
            scenario = yaml.safe_load(f)
        with open(court_path) as f:
            court = yaml.safe_load(f)

        diameters = {'jack': court['ball']['jack_diameter'], 'red': court['ball']['diameter'],
                     'blue': court['ball']['diameter']}
        self.balls = [RenderBall(b['type'], np.array([b['x'], b['y'], b['z']], float),
                                 diameters[b['type']] / 2) for b in scenario['balls']]
        c = court['court']
        self.surface_z = c['surface_z']
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'],
                           c['origin']['y'], c['origin']['y'] + c['width'])
        g = self.get_parameter
        marker_config = g('marker_config').value
        self.markers = load_markers(marker_config) if marker_config else []
        self.camera = Camera(g('width').value, g('height').value, g('fx').value, g('fy').value,
                             g('cx').value, g('cy').value)
        self.rng = np.random.default_rng()
        self.bridge = CvBridge()

        # RealSense の代わりに camera_link → optical の TF を出す
        static = TransformStamped()
        static.header.frame_id = 'camera_link'
        static.child_frame_id = OPTICAL_FRAME
        (static.transform.rotation.x, static.transform.rotation.y,
         static.transform.rotation.z, static.transform.rotation.w) = CAMERA_LINK_FROM_OPTICAL_QUAT
        self.static_broadcaster = StaticTransformBroadcaster(self)
        self.static_broadcaster.sendTransform(static)

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        self.color_pub = self.create_publisher(Image, '/camera/color/image_raw', 10)
        self.depth_pub = self.create_publisher(
            Image, '/camera/aligned_depth_to_color/image_raw', 10)
        self.info_pub = self.create_publisher(CameraInfo, '/camera/color/camera_info', 10)
        self.create_timer(1.0 / g('rate').value, self.on_timer)
        self.get_logger().info(f'合成カメラノードを起動しました (ボール {len(self.balls)} 個, マーカー {len(self.markers)} 枚)')

    def camera_info(self, stamp):
        cam = self.camera
        info = CameraInfo()
        info.header.stamp = stamp
        info.header.frame_id = OPTICAL_FRAME
        info.width, info.height = cam.width, cam.height
        info.distortion_model = 'plumb_bob'
        info.d = [0.0] * 5
        info.k = [cam.fx, 0.0, cam.cx, 0.0, cam.fy, cam.cy, 0.0, 0.0, 1.0]
        info.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]
        info.p = [cam.fx, 0.0, cam.cx, 0.0, 0.0, cam.fy, cam.cy, 0.0, 0.0, 0.0, 1.0, 0.0]
        return info

    def on_timer(self):
        try:
            tf = self.tf_buffer.lookup_transform('base_link', OPTICAL_FRAME, Time())
        except TransformException as e:
            self.get_logger().warning(f'カメラの位置 (TF) が分かりません: {e}', throttle_duration_sec=5.0)
            return
        color, depth = render(
            self.camera, transform_to_matrix(tf), self.balls, self.surface_z, self.court_rect,
            self.get_parameter('depth_noise_std').value, self.get_parameter('color_noise_std').value,
            self.rng, markers=self.markers)
        stamp = self.get_clock().now().to_msg()
        color_msg = self.bridge.cv2_to_imgmsg(color, 'bgr8')
        depth_msg = self.bridge.cv2_to_imgmsg(depth, '16UC1')
        for msg in (color_msg, depth_msg):
            msg.header.stamp = stamp
            msg.header.frame_id = OPTICAL_FRAME
        self.color_pub.publish(color_msg)
        self.depth_pub.publish(depth_msg)
        self.info_pub.publish(self.camera_info(stamp))


def main():
    rclpy.init()
    node = SyntheticCameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
