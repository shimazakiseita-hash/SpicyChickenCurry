"""固定カメラのカラー・深度画像からボールを検出し、base_link 座標で出すノード.

入力:  color_topic / depth_topic (カラーに位置合わせ済みの深度) / camera_info_topic
出力:  /boccia/balls (boccia_interfaces/BallArray, header.frame_id = target_frame)

処理の流れ:
  1. 3 つのトピックを時刻で揃えて受け取る (message_filters)
  2. 色でボール候補を探す (detection.find_blobs)
  3. 深度から 3 次元位置を求める (カメラ座標系)
  4. TF でカメラ座標系 → target_frame (base_link) に変換
  5. 台の上のボールの高さに無いものを捨てて、BallArray として出す
"""

import rclpy
import yaml
from boccia_interfaces.msg import Ball, BallArray
from cv_bridge import CvBridge
from geometry_msgs.msg import PointStamped
from message_filters import ApproximateTimeSynchronizer, Subscriber
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, Image
from tf2_geometry_msgs import do_transform_point
from tf2_ros import Buffer, TransformException, TransformListener

from boccia_perception import detection


class BallDetectorNode(Node):

    def __init__(self):
        super().__init__('ball_detector')
        self.declare_parameter('color_topic', '/camera/color/image_raw')
        self.declare_parameter('depth_topic', '/camera/aligned_depth_to_color/image_raw')
        self.declare_parameter('camera_info_topic', '/camera/color/camera_info')
        self.declare_parameter('target_frame', 'base_link')
        for kind in ('jack', 'red', 'red2', 'blue'):
            self.declare_parameter(f'{kind}_hsv_low', [0, 0, 0])
            self.declare_parameter(f'{kind}_hsv_high', [179, 255, 255])
        self.declare_parameter('min_radius_px', 5.0)
        self.declare_parameter('max_radius_px', 80.0)
        self.declare_parameter('min_depth', 0.2)
        self.declare_parameter('max_depth', 2.0)
        self.declare_parameter('max_height_error', 0.03)
        # boccia_bringup/config/court.yaml のパス (ボールの直径を読む. launch ファイルから渡す)
        self.declare_parameter('court_config', '')

        court_config = self.get_parameter('court_config').value
        if not court_config:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(court_config) as f:
            court = yaml.safe_load(f)
        ball = court['ball']
        self.surface_z = court['court']['surface_z']
        self.radius = {'jack': ball['jack_diameter'] / 2, 'red': ball['diameter'] / 2,
                       'blue': ball['diameter'] / 2}
        self.types = {'jack': Ball.TYPE_JACK, 'red': Ball.TYPE_RED, 'blue': Ball.TYPE_BLUE}

        self.target_frame = self.get_parameter('target_frame').value
        self.bridge = CvBridge()
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.balls_pub = self.create_publisher(BallArray, '/boccia/balls', 10)
        subs = [
            Subscriber(self, Image, self.get_parameter('color_topic').value),
            Subscriber(self, Image, self.get_parameter('depth_topic').value),
            Subscriber(self, CameraInfo, self.get_parameter('camera_info_topic').value),
        ]
        self.sync = ApproximateTimeSynchronizer(subs, queue_size=10, slop=0.05)
        self.sync.registerCallback(self.on_images)
        self.get_logger().info('ボール検出ノードを起動しました')

    def hsv_ranges(self):
        get = self.get_parameter
        pair = lambda k: (get(f'{k}_hsv_low').value, get(f'{k}_hsv_high').value)  # noqa: E731
        return {'jack': [pair('jack')], 'red': [pair('red'), pair('red2')], 'blue': [pair('blue')]}

    def on_images(self, color_msg: Image, depth_msg: Image, info_msg: CameraInfo):
        color = self.bridge.imgmsg_to_cv2(color_msg, 'bgr8')
        depth = self.bridge.imgmsg_to_cv2(depth_msg, 'passthrough')
        # RealSense は 16UC1 [mm]、Gazebo のカメラは 32FC1 [m]
        depth_scale = 1.0 if depth_msg.encoding == '32FC1' else 0.001
        fx, fy, cx, cy = info_msg.k[0], info_msg.k[4], info_msg.k[2], info_msg.k[5]
        # 画像のゆがみ (レンズの歪み) は補正していない. RealSense のカラー画像は歪みがほぼ 0

        try:
            tf = self.tf_buffer.lookup_transform(self.target_frame, color_msg.header.frame_id, Time())
        except TransformException as e:
            self.get_logger().warning(f'カメラの位置 (TF) が分かりません: {e}', throttle_duration_sec=5.0)
            return

        blobs = detection.find_blobs(
            color, self.hsv_ranges(),
            self.get_parameter('min_radius_px').value, self.get_parameter('max_radius_px').value)

        out = BallArray()
        out.header.stamp = color_msg.header.stamp
        out.header.frame_id = self.target_frame
        min_depth, max_depth = self.get_parameter('min_depth').value, self.get_parameter('max_depth').value
        for blob in blobs:
            d = detection.surface_depth(depth, blob.u, blob.v, blob.radius_px, depth_scale)
            if d is None or not min_depth <= d <= max_depth:
                continue   # 深度が取れない・範囲外 (測定エラー) は捨てる
            radius = self.radius[blob.kind]
            p = detection.ball_center(blob.u, blob.v, d, radius, fx, fy, cx, cy)
            point = PointStamped()
            point.header = color_msg.header
            point.point.x, point.point.y, point.point.z = map(float, p)
            ball = Ball()
            ball.type = self.types[blob.kind]
            ball.position = do_transform_point(point, tf).point
            if abs(ball.position.z - (self.surface_z + radius)) > self.get_parameter('max_height_error').value:
                continue   # 台の上に無い (ロボットの部品や、持ち上げたボール)
            ball.diameter = float(2 * blob.radius_px * d / fx)   # 画像上の大きさから見積もった直径
            ball.confidence = blob.score
            out.balls.append(ball)
        self.balls_pub.publish(out)


def main():
    rclpy.init()
    node = BallDetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
