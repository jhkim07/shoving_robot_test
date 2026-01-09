#!/bin/bash
# 로봇 깨끗하게 시작하는 스크립트 (기존 프로세스 정리 포함)

cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

echo "=== 로봇 프로세스 정리 ==="

# 모든 로봇 관련 프로세스 종료
pkill -9 -f dlrobot_robot_node 2>/dev/null
pkill -9 -f "ros2.*dlrobot" 2>/dev/null
pkill -9 -f "ros2 topic pub.*cmd_vel" 2>/dev/null

sleep 2

# 시리얼 포트 확인
if lsof /dev/ttyACM0 >/dev/null 2>&1; then
    echo "경고: /dev/ttyACM0이 여전히 사용 중입니다."
    lsof /dev/ttyACM0
    echo "프로세스를 수동으로 종료해주세요."
    exit 1
fi

echo "✓ 모든 프로세스 정리 완료"
echo ""

# 로봇 시작
echo "=== 로봇 시작 ==="
./start_robot.sh
