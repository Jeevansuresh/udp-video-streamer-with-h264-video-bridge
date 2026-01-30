#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import sys

class CamViewer(Node):
    def __init__(self, port):
        super().__init__('cam_viewer_' + port)
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image,
            f'/camera_{port}/image_raw',
            self.callback,
            10
        )
        self.window = f'Camera {port}'

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        cv2.imshow(self.window, frame)
        cv2.waitKey(1)

def main():
    rclpy.init()
    port = sys.argv[1]
    node = CamViewer(port)
    rclpy.spin(node)
    node.destroy_node()
    cv2.destroyAllWindows()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


'''
ros2 run your_pkg cam_viewer.py 5000
ros2 run your_pkg cam_viewer.py 5001

'''