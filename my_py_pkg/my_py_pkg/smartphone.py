#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
 
 
class SmartphoneNode(Node): # MODIFY class NAME
    def __init__(self):
        super().__init__("smartphone") # MODIFY node NAME
        self.subscriber_ = self.create_subscription(
            String, "robot_news", self.callback_robot_news,10)#callback func

        self.get_logger().info("subscriber running")

    def callback_robot_news(self, msg: String): #will be called auto when received msg
        self.get_logger().info("Received:" + msg.data)


 
 
def main(args=None):
    rclpy.init(args=args)
    node = SmartphoneNode() # match class name
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()