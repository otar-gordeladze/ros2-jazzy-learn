#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
 
class NumberCounter(Node): # MODIFY class NAME
    def __init__(self):
        super().__init__("number_counter") # MODIFY node NAME

        self.counter_ = 0
        
        self.subscriber_ = self.create_subscription(
            Int64, "number", self.callback_number_counter, 10)

        self.publisher_ = self.create_publisher(Int64, "number_count", 10)

        self.get_logger().info("launched number counter")

    def callback_number_counter(self, msg: Int64):
        # self.get_logger().info(str(msg.data))
        self.counter_ += 1
        # self.get_logger().info(str(self.counter_))

        #publish part

        msg_out = Int64()
        msg_out.data = self.counter_
        self.publisher_.publish(msg_out)

 
def main(args=None):
    rclpy.init(args=args)
    node = NumberCounter() # match class name
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()