"""画像をクリックして、その画素の HSV と検出の設定に合う色を調べる. q で終了する."""

from pathlib import Path

import cv2
import rclpy
import yaml
from ament_index_python.packages import get_package_share_directory
from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image

from boccia_perception import detection


class HsvChecker(Node):

    def __init__(self):
        super().__init__('check_hsv')
        default = Path(get_package_share_directory('boccia_perception')) / 'config' / 'ball_detector.yaml'
        config = self.declare_parameter('detector_config', str(default)).value
        topic = self.declare_parameter('image_topic', '/camera/color/image_raw').value
        with open(config) as f:
            params = yaml.safe_load(f)['ball_detector']['ros__parameters']
        self.ranges = detection.hsv_ranges(params.get)
        self.bridge = CvBridge()
        self.image = None
        self.create_subscription(Image, topic, self.on_image, qos_profile_sensor_data)
        cv2.namedWindow('HSV')
        cv2.setMouseCallback('HSV', self.on_click)

    def on_image(self, msg):
        self.image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        cv2.imshow('HSV', self.image)

    def on_click(self, event, x, y, flags, param):
        if event != cv2.EVENT_LBUTTONDOWN or self.image is None:
            return
        if not (0 <= y < self.image.shape[0] and 0 <= x < self.image.shape[1]):
            return
        hsv = cv2.cvtColor(self.image[y:y + 1, x:x + 1], cv2.COLOR_BGR2HSV)
        matches = [kind for kind, ranges in self.ranges.items() if detection.hsv_mask(hsv, ranges)[0, 0]]
        name = ', '.join(matches) or '該当なし'
        self.get_logger().info(f'({x}, {y}) HSV={hsv[0, 0].tolist()} 判定={name}')


def main():
    rclpy.init()
    node = HsvChecker()
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.03)
            if cv2.waitKey(1) == ord('q'):
                break
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.try_shutdown()
