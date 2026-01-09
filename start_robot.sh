#!/bin/bash
# 로봇 시작 스크립트 (올바른 파라미터로)

cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

echo "=== DLROBOT 로봇 시작 ==="
echo "중요: akm_cmd_vel을 'none'으로 설정해야 /cmd_vel 명령이 작동합니다!"

# 기존 노드 종료
pkill -f dlrobot_robot_node 2>/dev/null
sleep 1

# 로봇 노드 시작 (akm_cmd_vel=none으로 설정)
# 백그라운드 실행 시 에러를 무시하고 실행
nohup ros2 run turn_on_dlrobot_robot dlrobot_robot_node --ros-args \
    -p usart_port_name:=/dev/ttyACM0 \
    -p serial_baud_rate:=115200 \
    -p akm_cmd_vel:=none \
    -p cmd_vel:=cmd_vel > /dev/null 2>&1 &

sleep 2
echo ""
echo "로봇 노드가 시작되었습니다!"
echo ""
echo "제어 명령 예시:"
echo "  ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \\"
echo "    '{linear: {x: 0.2, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}' --once"
echo ""
echo "상태 확인:"
echo "  ros2 topic echo /odom_combined"
echo ""
