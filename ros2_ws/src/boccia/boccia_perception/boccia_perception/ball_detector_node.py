"""固定カメラのカラー・深度画像からボールを検出し、base_link 座標で出すノード.

入力:  color_topic / depth_topic (カラーに位置合わせ済みの深度) / camera_info_topic
出力:  /boccia/balls (boccia_interfaces/BallArray, header.frame_id = target_frame)

       /boccia/debug_image (sensor_msgs/Image, bgr8) に採った候補を緑、捨てた候補を赤で描く.
       publish_debug が true で購読者がいるときだけ出す.

処理の流れ:
  1. 3 つのトピックを時刻で揃えて受け取る (message_filters)
  2. 色でボール候補を探す (detection.find_blobs)
  3. ボールの位置を求める (position_method)
       plane: 視線とボールの中心の高さの平面の交点. 深度を使わない. 手首のカメラはこちら
       depth: 深度から 3 次元位置を求めて、TF で target_frame に変換する. 固定カメラはこちらでもよい
       hybrid: 深度が取れないときや高さが合わないときは、大きさも確かめて plane に切り替える
  4. ボールらしくないものを捨てる
       plane: 画像の上の大きさが、その位置のボールの大きさと大きく違うもの
       depth: 台の上のボールの高さに無いもの
  5. BallArray として出す
"""

import cv2
import numpy as np
import rclpy
import yaml
from boccia_interfaces.msg import Ball, BallArray
from cv_bridge import CvBridge
from message_filters import ApproximateTimeSynchronizer, Subscriber
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, Image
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
        self.declare_parameter('min_circularity', 0.0)
        self.declare_parameter('publish_debug', True)
        self.declare_parameter('min_depth', 0.2)
        self.declare_parameter('max_depth', 2.0)
        self.declare_parameter('max_height_error', 0.03)
        # 床のコート (court.yaml の surface_z) のほかに、ボールが乗る面の高さ [m] (base_link). 机の上の置き場は 0
        self.declare_parameter('extra_surfaces', [0.0])
        # plane: 視線と台の交点 / depth: 深度
        self.declare_parameter('position_method', 'plane')
        # plane のとき、画像の上の半径がボールの見えるはずの半径からこの割合より違えば捨てる
        self.declare_parameter('max_size_error', 0.35)
        # boccia_bringup/config/court.yaml のパス (ボールの直径を読む. launch ファイルから渡す)
        self.declare_parameter('court_config', '')

        court_config = self.get_parameter('court_config').value
        if not court_config:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(court_config) as f:
            court = yaml.safe_load(f)
        ball = court['ball']
        self.surface_z = court['court']['surface_z']
        # ボールがありうる場所 (それ以外の検出は、壁・紙・反射・ロボットの部品などとして捨てる)
        c, a = court['court'], court.get('supply_area')
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'], c['origin']['y'], c['origin']['y'] + c['width'])
        self.supply_rect = (a['x_min'], a['x_max'], a['y_min'], a['y_max']) if a else None
        # 置き場 (机の上) に置くのはロボットの色のボールだけ
        self.robot_type = Ball.TYPE_RED if court.get('team_color', 'red') == 'red' else Ball.TYPE_BLUE
        self.declare_parameter('camera_roll_correction_deg', 0.0)   # カメラの光軸のまわりの取り付けの補正 [度]
        self.declare_parameter('use_regions', True)
        # 白いジャックは、まわりの面より盛り上がっているものだけ採る (白い床のタイル・反射・継ぎ目を落とす). 0 で無効
        self.declare_parameter('jack_min_bump', 0.03)
        self.declare_parameter('debug', False)   # true にすると、候補を捨てた理由をログに出す (1 秒に 1 回)
        self.declare_parameter('court_region_margin', 0.15)    # 床: コートの外にこれだけ出たボールまで採る [m]
        self.declare_parameter('supply_region_margin', 0.08)   # 机の上: 置き場の外にこれだけ出たボールまで採る [m]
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
        return detection.hsv_ranges(lambda name: self.get_parameter(name).value)

    def on_images(self, color_msg: Image, depth_msg: Image, info_msg: CameraInfo):
        color = self.bridge.imgmsg_to_cv2(color_msg, 'bgr8')
        depth = self.bridge.imgmsg_to_cv2(depth_msg, 'passthrough')
        # RealSense は 16UC1 [mm]、Gazebo のカメラは 32FC1 [m]
        depth_scale = 1.0 if depth_msg.encoding == '32FC1' else 0.001
        fx, fy, cx, cy = info_msg.k[0], info_msg.k[4], info_msg.k[2], info_msg.k[5]
        method = self.get_parameter('position_method').value
        # 画像のゆがみ (レンズの歪み) は補正していない. RealSense のカラー画像は歪みがほぼ 0

        try:
            tf = self.tf_buffer.lookup_transform(self.target_frame, color_msg.header.frame_id, Time())
        except TransformException as e:
            self.get_logger().warning(f'カメラの位置 (TF) が分かりません: {e}', throttle_duration_sec=5.0)
            return

        blobs = detection.find_blobs(
            color, self.hsv_ranges(),
            self.get_parameter('min_radius_px').value, self.get_parameter('max_radius_px').value,
            min_circularity=self.get_parameter('min_circularity').value)
        debug = None
        if self.get_parameter('publish_debug').value and self.debug_pub.get_subscription_count() > 0:
            debug = color.copy()

        out = BallArray()
        out.header.stamp = color_msg.header.stamp
        out.header.frame_id = self.target_frame
        min_depth, max_depth = self.get_parameter('min_depth').value, self.get_parameter('max_depth').value
        rotation, camera_position = transform_to_matrix(tf)
        # 手首のカメラの取り付けの向きの補正 (カメラの光軸のまわりの回転). 実機の手首のカメラは、URDF の想定に対して
        # 上下逆さまに付いている (2026-12-19、床に置いた 3 個の位置から確かめた) ので 180 度
        roll = np.radians(self.get_parameter('camera_roll_correction_deg').value)
        if roll:
            c, s = np.cos(roll), np.sin(roll)
            rotation = rotation @ np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
        max_size_error = self.get_parameter('max_size_error').value
        max_height_error = self.get_parameter('max_height_error').value
        reasons = []   # debug: 捨てた理由
        min_bump = self.get_parameter('jack_min_bump').value
        surfaces = [self.surface_z] + list(self.get_parameter('extra_surfaces').value)   # 床と、机の上の置き場
        for blob in blobs:
            radius = self.radius[blob.kind]
            result, reason = None, ''
            if blob.kind == 'jack' and min_bump > 0:
                # 白いジャックは、まわりの面より盛り上がっているものだけ (白い床のタイル・反射を落とす)
                bump = detection.bump_height(depth, blob.u, blob.v, blob.radius_px, fx, fy, cx, cy,
                                             rotation, camera_position, depth_scale)
                if bump is None or bump < min_bump:
                    reason = f'盛り上がりが足りない ({"測れない" if bump is None else f"{bump * 100:.1f} cm"})'
            if not reason:
                d = None
                if method != 'plane':
                    d = detection.surface_depth(depth, blob.u, blob.v, blob.radius_px, depth_scale)
                # 面ごとに位置を求め、画像の大きさが一番合う面を採る
                best = None
                for surface in surfaces:
                    r = detection.ball_position(
                        blob, method, d, radius, surface, fx, fy, cx, cy,
                        rotation, camera_position, min_depth=min_depth, max_depth=max_depth,
                        max_height_error=max_height_error, max_size_error=max_size_error)
                    if r is None:
                        continue
                    error = abs(blob.radius_px / detection.expected_radius_px(r[0], radius, fx, camera_position) - 1.0)
                    if best is None or error < best[0]:
                        best = (error, r)
                if best is None:
                    reason = '位置が求まらない (大きさ・高さが合わない)'
                else:
                    result = best[1]
            ball = None
            if result is not None:
                ball = Ball()
                ball.type = self.types[blob.kind]
                ball.confidence = blob.score
                p, ball.diameter = result
                ball.position.x, ball.position.y, ball.position.z = map(float, p)
                if self.get_parameter('use_regions').value and not self.in_region(ball):
                    reason = f'場所の外 ({ball.position.x:.2f}, {ball.position.y:.2f}, {ball.position.z:.2f})'
                    ball = None
            if reason:
                reasons.append(f'{blob.kind} ({blob.u:.0f},{blob.v:.0f}) r={blob.radius_px:.0f}px: {reason}')
            if debug is not None:
                u, v, r = round(blob.u), round(blob.v), round(blob.radius_px)
                color_bgr = (0, 0, 255) if ball is None else (0, 255, 0)
                cv2.circle(debug, (u, v), r, color_bgr, 2)
                if ball is not None:
                    label = f'{blob.kind} ({ball.position.x:.2f}, {ball.position.y:.2f}, {ball.position.z:.2f}) m'
                    font = cv2.FONT_HERSHEY_SIMPLEX
                    width = cv2.getTextSize(label, font, 0.45, 1)[0][0]
                    origin = (max(0, min(u - r, debug.shape[1] - width)), max(15, v - r - 5))
                    cv2.putText(debug, label, origin, font, 0.45, color_bgr, 1, cv2.LINE_AA)
            if ball is None:
                continue
            out.balls.append(ball)
        # ジャックは 1 個だけ. 白がいくつか見えたら、一番ボールらしいものだけを残す
        jacks = [b for b in out.balls if b.type == Ball.TYPE_JACK]
        if len(jacks) > 1:
            best = max(jacks, key=lambda b: b.confidence)
            out.balls = [b for b in out.balls if b.type != Ball.TYPE_JACK or b is best]
        if self.get_parameter('debug').value:
            self.get_logger().info(f'候補 {len(blobs)} 個、採った {len(out.balls)} 個. 捨てた: {reasons[:8]}',
                                   throttle_duration_sec=1.0)
        self.balls_pub.publish(out)
        if debug is not None:
            msg = self.bridge.cv2_to_imgmsg(debug, 'bgr8')
            msg.header = color_msg.header
            self.debug_pub.publish(msg)

    def in_region(self, ball):
        """床のボールはコートのまわり、机の上はロボットの色のボールが置き場のまわりにあるときだけ True."""
        position = ball.position
        def inside(rect, margin):
            return (rect is not None and rect[0] - margin <= position.x <= rect[1] + margin
                    and rect[2] - margin <= position.y <= rect[3] + margin)
        on_floor = position.z < self.surface_z / 2   # 床 (surface_z) と机 (0) の真ん中より低ければ床
        if on_floor:
            return inside(self.court_rect, self.get_parameter('court_region_margin').value)
        return (ball.type == self.robot_type
                and inside(self.supply_rect, self.get_parameter('supply_region_margin').value))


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
