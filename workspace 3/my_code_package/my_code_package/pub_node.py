import rclpy
from std_msgs.msg import String

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('hello_world')
    publisher = node.create_publisher(String, 'chatter', 10)
    msg = String()
    msg.data = "hello world"

    while rclpy.ok():
        publisher.publish(msg)
        node.get_logger().info('publishing: "%s"' % msg.data)

    node.destroy_node()  
    rclpy.shutdown() 

if __name__ == '__main__' :
    main()