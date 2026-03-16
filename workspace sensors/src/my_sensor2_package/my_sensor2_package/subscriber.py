import rclpy
from geometry_msgs.msg import Twist

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('sensor_subscriber')     

    def chatter_callback(msg):
        node.get_logger().info('I heard: linear x=%s , angular z=%s' % (msg.linear.x , msg.angular.z))
    node.create_subscription(Twist, 'robot_sensors',chatter_callback, 10)

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__' :
    main()   