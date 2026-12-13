import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class ObstacleStopNode(Node):

    def __init__(self):
        super().__init__('obstacle_stop_node')

        self.obstacle_detected = True
        self.scan_received = False

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            qos_profile_sensor_data
        )

        self.timer = self.create_timer(
            0.1,
            self.control_robot
        )

        self.get_logger().info(
            'Obstacle Stop Controller Started'
        )

    def scan_callback(self, msg):

        self.scan_received = True
        self.obstacle_detected = False

        for i, distance in enumerate(msg.ranges):

            angle = msg.angle_min + i * msg.angle_increment

            if -math.pi / 6 <= angle <= math.pi / 6:

                if (math.isfinite(distance)
                        and msg.range_min <= distance < 0.5):

                    self.obstacle_detected = True
                    break

        self.get_logger().info(
            f'Obstacle detected: {self.obstacle_detected}'
        )

    def control_robot(self):

        velocity = Twist()

        if not self.scan_received:
            velocity.linear.x = 0.0
            velocity.angular.z = 0.0

        elif self.obstacle_detected:
            velocity.linear.x = 0.0
            velocity.angular.z = 0.0

        else:
            velocity.linear.x = 0.2
            velocity.angular.z = 0.0

        self.publisher.publish(velocity)


def main(args=None):

    rclpy.init(args=args)

    node = ObstacleStopNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        stop = Twist()
        node.publisher.publish(stop)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
