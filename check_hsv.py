#!/usr/bin/env python3
import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class HsvChecker(Node):

    def __init__(self):
        super().__init__('hsv_checker')
        self.bridge = CvBridge()
        self.latest_bgr = None
        self.latest_hsv = None

        # ball_detector.yaml に合わせたトピック名
        self.subscription = self.create_subscription(
            Image, '/camera/color/image_raw', self.image_callback, 10
        )

        self.window_name = 'HSV Checker (Click to inspect, Q to quit)'
        cv2.namedWindow(self.window_name, cv2.WINDOW_AUTOSIZE)
        cv2.setMouseCallback(self.window_name, self.mouse_callback)

        self.get_logger().info(
            'HsvChecker started. Waiting for /camera/color/image_raw ...'
        )
        self.get_logger().info(
            'ウィンドウ上の確認したい場所をクリックするとHSV値が表示されます。'
        )

    def image_callback(self, msg: Image):
        try:
            # ROS Image -> OpenCV BGR
            bgr_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            self.latest_bgr = bgr_image
            # BGR -> HSV (OpenCV: H 0-179, S 0-255, V 0-255)
            self.latest_hsv = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2HSV)

            cv2.imshow(self.window_name, self.latest_bgr)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.get_logger().info('終了キー(q)が押されました。')
                rclpy.shutdown()
        except Exception as e:
            self.get_logger().error(f'画像変換エラー: {e}')

    def mouse_callback(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            if self.latest_hsv is None:
                self.get_logger().warn('まだ画像を受信していません。')
                return

            h, s, v = self.latest_hsv[y, x]
            b, g, r = self.latest_bgr[y, x]

            # ball_detector.yaml の現在の閾値でどれに判定されるかチェック
            detected = self.check_yaml_threshold(int(h), int(s), int(v))

            print(
                f'[Click (x={x:3d}, y={y:3d})] '
                f'HSV: [{h:3d}, {s:3d}, {v:3d}] | '
                f'RGB: ({r:3d}, {g:3d}, {b:3d}) -> 判定: {detected}'
            )

    def check_yaml_threshold(self, h: int, s: int, v: int) -> str:
        # ball_detector.yaml の現行値との照合
        if 0 <= h <= 179 and 0 <= s <= 45 and 170 <= v <= 255:
            return 'Jack (白)'
        if (0 <= h <= 10 or 170 <= h <= 179) and 120 <= s <= 255 and 70 <= v <= 255:
            return 'Red (赤)'
        if 100 <= h <= 130 and 120 <= s <= 255 and 50 <= v <= 255:
            return 'Blue (青)'
        return 'None (範囲外)'
    #ここにある値を手動でball_detector.yamlに入れます


def main(args=None):
    rclpy.init(args=args)
    node = HsvChecker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()


if __name__ == '__main__':
    main()
