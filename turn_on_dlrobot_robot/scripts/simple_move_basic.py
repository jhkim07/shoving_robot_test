#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
매우 간단한 앞뒤 이동 노드 (기본 버전) - ROS2
코드를 이해하기 쉽게 최소한의 기능만 구현
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class SimpleMoveBasic(Node):
    def __init__(self):
        super().__init__('simple_move_basic')
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        
        self.state = 'forward'
        self.state_start_time = time.time()
        
        self.get_logger().info("간단한 앞뒤 이동 노드 시작")
        self.get_logger().info("Ctrl+C로 중지하세요")
    
    def move_forward(self, speed=0.2):
        """앞으로 이동"""
        twist = Twist()
        twist.linear.x = float(speed)
        self.cmd_vel_pub.publish(twist)
        self.get_logger().info(f"앞으로 이동: {speed} m/s")
    
    def move_backward(self, speed=-0.2):
        """뒤로 이동"""
        twist = Twist()
        twist.linear.x = float(speed)
        self.cmd_vel_pub.publish(twist)
        self.get_logger().info(f"뒤로 이동: {speed} m/s")
    
    def stop(self):
        """정지"""
        twist = Twist()
        twist.linear.x = 0.0
        self.cmd_vel_pub.publish(twist)
        self.get_logger().info("정지")
    
    def timer_callback(self):
        """타이머 콜백"""
        elapsed = time.time() - self.state_start_time
        
        if self.state == 'forward':
            if elapsed < 3.0:
                self.move_forward(0.2)
            else:
                self.get_logger().info("=== 정지 ===")
                self.state = 'stop1'
                self.state_start_time = time.time()
                
        elif self.state == 'stop1':
            if elapsed < 1.0:
                self.stop()
            else:
                self.get_logger().info("=== 뒤로 이동 ===")
                self.state = 'backward'
                self.state_start_time = time.time()
                
        elif self.state == 'backward':
            if elapsed < 3.0:
                self.move_backward(-0.2)
            else:
                self.get_logger().info("=== 정지 ===")
                self.state = 'stop2'
                self.state_start_time = time.time()
                
        elif self.state == 'stop2':
            if elapsed < 1.0:
                self.stop()
            else:
                self.get_logger().info("=== 앞으로 이동 ===")
                self.state = 'forward'
                self.state_start_time = time.time()

def main(args=None):
    rclpy.init(args=args)
    mover = SimpleMoveBasic()
    
    try:
        rclpy.spin(mover)
    except KeyboardInterrupt:
        pass
    finally:
        mover.stop()
        mover.get_logger().info("노드 종료")
        mover.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

