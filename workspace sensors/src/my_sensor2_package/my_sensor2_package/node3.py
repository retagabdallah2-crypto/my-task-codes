import rclpy
from geometry_msgs.msg import Twist

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('sensor3')
    publisher = node.create_publisher(Twist, 'robot_sensors', 10)
    msg = Twist()
######################################
    def timer_callback():
        msg.linear.x = -0.5
        msg.angular.z = 0.0
        publisher.publish(msg)
        node.get_logger().info('publishing sensor velocity: -0.5')
#############################################
    timer = node.create_timer(0.3, timer_callback)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown() 

if __name__ == '__main__' :
    main()       