#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import sys

class UDPCamPublisher(Node):
    def __init__(self, port):
        super().__init__('udp_cam_publisher_' + port)
        self.publisher_ = self.create_publisher(Image, f'/camera_{port}/image_raw', 10)
        self.bridge = CvBridge()

        self.cap = cv2.VideoCapture(
            f'udp://0.0.0.0:{port}?overrun_nonfatal=1&buffer_size=200000',
            cv2.CAP_FFMPEG
        )

        self.timer = self.create_timer(0.01, self.publish_frame)

    def publish_frame(self):
        ret, frame = self.cap.read()
        if not ret or frame is None:
            return
        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        self.publisher_.publish(msg)

def main():
    rclpy.init()
    port = sys.argv[1]
    node = UDPCamPublisher(port)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


'''
ros2 run your_pkg udp_cam_publisher.py 5000
ros2 run your_pkg udp_cam_publisher.py 5001
/camera_5000/image_raw
/camera_5001/image_raw

'''