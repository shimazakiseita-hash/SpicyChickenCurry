"""固定・手首カメラのカラー・深度画像からボールを検出し、base_link 座標で出すノード."""

import cv2
import numpy as np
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


def transform_to_matrix(tf):
    """TransformStamped → (回転行列 3×3, 位置)."""
    q, t = tf.transform.rotation, tf.transform.translation
    x, y, z, w = q.x, q.y, q.z, q.w
    rotation = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    return rotation, np.array([t.x, t.y, t.z])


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
        self.declare_parameter('position_method', 'hybrid')
        self.declare_parameter('max_size_error', 0.35)
        self.declare_parameter('court_config', '')
        self.declare_parameter('publish_debug', True)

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
        self.debug_pub = self.create_publisher(Image, '/boccia/debug_image', 10)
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
        depth_scale = 1.0 if depth_msg.encoding == '32FC1' else 0.001
        fx, fy, cx, cy = info_msg.k[0], info_msg.k[4], info_msg.k[2], info_msg.k[5]
        mode = self.get_parameter('position_method').value
        publish_debug = self.get_parameter('publish_debug').value
        vis = color.copy() if publish_debug else None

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
        rotation, camera_position = transform_to_matrix(tf)
        max_size_error = self.get_parameter('max_size_error').value

        for blob in blobs:
            radius = self.radius[blob.kind]
            ball = Ball()
            ball.type = self.types[blob.kind]
            ball.confidence = blob.score

            d = detection.surface_depth(depth, blob.u, blob.v, blob.radius_px, depth_scale)
            valid_d = d is not None and min_depth <= d <= max_depth
            use_depth = (mode == 'depth') or (mode == 'hybrid' and valid_d)

            accepted = False
            if use_depth:
                if valid_d:
                    p = detection.ball_center(blob.u, blob.v, d, radius, fx, fy, cx, cy)
                    point = PointStamped()
                    point.header = color_msg.header
                    point.point.x, point.point.y, point.point.z = map(float, p)
                    ball.position = do_transform_point(point, tf).point
                    if abs(ball.position.z - (self.surface_z + radius)) <= self.get_parameter('max_height_error').value:
                        ball.diameter = detection.estimate_diameter(blob.radius_px, d, radius, fx)
                        accepted = True
            else:
                p = detection.ball_on_plane(blob.u, blob.v, self.surface_z + radius, fx, fy, cx, cy,
                                            rotation, camera_position)
                if p is not None:
                    expected = detection.expected_radius_px(p, radius, fx, camera_position)
                    if abs(blob.radius_px / expected - 1.0) <= max_size_error:
                        ball.position.x, ball.position.y, ball.position.z = map(float, p)
                        ball.diameter = 2.0 * radius
                        accepted = True

            if accepted:
                out.balls.append(ball)
                if publish_debug:
                    cv2.circle(vis, (int(blob.u), int(blob.v)), int(blob.radius_px), (0, 255, 0), 2)
                    label = f'{blob.kind} ({ball.position.x:.2f},{ball.position.y:.2f})'
                    cv2.putText(vis, label, (int(blob.u - blob.radius_px), int(blob.v - blob.radius_px - 5)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1)
            elif publish_debug:
                cv2.circle(vis, (int(blob.u), int(blob.v)), int(blob.radius_px), (0, 0, 255), 2)

        self.balls_pub.publish(out)
        if publish_debug:
            debug_msg = self.bridge.cv2_to_imgmsg(vis, 'bgr8')
            debug_msg.header = color_msg.header
            self.debug_pub.publish(debug_msg)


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
