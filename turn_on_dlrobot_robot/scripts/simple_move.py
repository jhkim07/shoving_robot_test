#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
간단한 앞뒤 이동 노드 (ROS2)
로봇을 일정 시간 앞으로 이동시킨 후, 뒤로 이동시킵니다.
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class SimpleMove(Node):
    def __init__(self):
        super().__init__('simple_move')
        
        # cmd_vel 토픽 발행자 생성
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        
        # ROS 파라미터에서 설정값 읽기 (기본값 제공)
        self.declare_parameter('forward_speed', 0.2)  # 앞으로 가는 속도 (m/s)
        self.declare_parameter('backward_speed', -0.2)  # 뒤로 가는 속도 (m/s)
        self.declare_parameter('move_duration', 3.0)  # 각 방향으로 이동하는 시간 (초)
        self.declare_parameter('stop_duration', 1.0)  # 정지 시간 (초)
        
        self.forward_speed = self.get_parameter('forward_speed').get_parameter_value().double_value
        self.backward_speed = self.get_parameter('backward_speed').get_parameter_value().double_value
        self.move_duration = self.get_parameter('move_duration').get_parameter_value().double_value
        self.stop_duration = self.get_parameter('stop_duration').get_parameter_value().double_value
        
        self.get_logger().info("Simple Move Node 시작")
        self.get_logger().info(f"앞으로 속도: {self.forward_speed:.2f} m/s")
        self.get_logger().info(f"뒤로 속도: {self.backward_speed:.2f} m/s")
        self.get_logger().info(f"이동 시간: {self.move_duration:.2f} 초")
        
        # 타이머 생성 (10Hz로 명령 발행)
        self.timer = self.create_timer(0.1, self.timer_callback)
        
        # 상태 변수
        self.state = 'forward'  # 'forward', 'stop1', 'backward', 'stop2'
        self.state_start_time = self.get_clock().now()
        
    def move_forward(self):
        """앞으로 이동"""
        twist = Twist()
        twist.linear.x = float(self.forward_speed)
        twist.linear.y = 0.0
        twist.linear.z = 0.0
        twist.angular.x = 0.0
        twist.angular.y = 0.0
        twist.angular.z = 0.0
        return twist
    
    def move_backward(self):
        """뒤로 이동"""
        twist = Twist()
        twist.linear.x = float(self.backward_speed)
        twist.linear.y = 0.0
        twist.linear.z = 0.0
        twist.angular.x = 0.0
        twist.angular.y = 0.0
        twist.angular.z = 0.0
        return twist
    
    def stop(self):
        """정지"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.linear.y = 0.0
        twist.linear.z = 0.0
        twist.angular.x = 0.0
        twist.angular.y = 0.0
        twist.angular.z = 0.0
        return twist
    
    def timer_callback(self):
        """타이머 콜백 - 상태 머신으로 동작"""
        elapsed = (self.get_clock().now() - self.state_start_time).nanoseconds / 1e9
        
        if self.state == 'forward':
            if elapsed < self.move_duration:
                self.cmd_vel_pub.publish(self.move_forward())
            else:
                self.get_logger().info("정지 중...")
                self.state = 'stop1'
                self.state_start_time = self.get_clock().now()
                
        elif self.state == 'stop1':
            if elapsed < self.stop_duration:
                self.cmd_vel_pub.publish(self.stop())
            else:
                self.get_logger().info("뒤로 이동 중...")
                self.state = 'backward'
                self.state_start_time = self.get_clock().now()
                
        elif self.state == 'backward':
            if elapsed < self.move_duration:
                self.cmd_vel_pub.publish(self.move_backward())
            else:
                self.get_logger().info("정지 중...")
                self.state = 'stop2'
                self.state_start_time = self.get_clock().now()
                
        elif self.state == 'stop2':
            if elapsed < self.stop_duration:
                self.cmd_vel_pub.publish(self.stop())
            else:
                self.get_logger().info("앞으로 이동 중...")
                self.state = 'forward'
                self.state_start_time = self.get_clock().now()

def main(args=None):
    rclpy.init(args=args)
    mover = SimpleMove()
    
    try:
        rclpy.spin(mover)
    except KeyboardInterrupt:
        pass
    finally:
        # 종료 시 정지
        mover.cmd_vel_pub.publish(mover.stop())
        mover.get_logger().info("노드 종료")
        mover.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

