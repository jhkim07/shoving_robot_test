#!/bin/bash
# 로봇 디버깅 스크립트

cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

echo "=== 로봇 디버깅 정보 ==="
echo ""

echo "1. 시리얼 포트 상태:"
ls -l /dev/ttyACM0 2>/dev/null || echo "  ❌ /dev/ttyACM0 없음"
echo ""

echo "2. 실행 중인 노드:"
ps aux | grep dlrobot_robot_node | grep -v grep || echo "  ❌ 노드 실행 안 됨"
echo ""

echo "3. 활성 토픽:"
ros2 topic list 2>/dev/null | grep -E "cmd_vel|odom|imu|voltage" || echo "  ❌ 토픽 없음"
echo ""

echo "4. cmd_vel 토픽 정보:"
timeout 1 ros2 topic info /cmd_vel 2>/dev/null || echo "  ❌ cmd_vel 토픽 없음"
echo ""

echo "5. 오도메트리 발행 주기:"
timeout 2 ros2 topic hz /odom_combined 2>&1 | grep "average rate" || echo "  ❌ 오도메트리 데이터 없음"
echo ""

echo "6. 최신 오도메트리 데이터:"
timeout 1 ros2 topic echo /odom_combined --once 2>&1 | grep -A 5 "twist:" | head -10 || echo "  ❌ 데이터 없음"
echo ""

echo "7. 전압 데이터:"
timeout 1 ros2 topic echo /PowerVoltage --once 2>&1 | grep "data:" || echo "  ❌ 전압 데이터 없음"
echo ""

echo "=== 진단 완료 ==="
echo ""
echo "문제 해결 방법:"
echo "1. 하위 컨트롤러(STM32)가 전원이 켜져 있는지 확인"
echo "2. 시리얼 케이블 연결 확인"
echo "3. 하위 컨트롤러 펌웨어가 올바른지 확인"
echo "4. 시리얼 포트 권한 확인: sudo usermod -a -G dialout \$USER"
echo ""
