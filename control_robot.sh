#!/bin/bash
# 로봇 제어 스크립트 (개선 버전)

cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

echo "=== DLROBOT 로봇 제어 ==="
echo ""
echo "사용법:"
echo "  $0 [명령] [속도]"
echo ""
echo "명령어:"
echo "  start     - 로봇 노드 시작 (akm_cmd_vel=none으로 설정)"
echo "  forward   - 앞으로 이동 (기본: 0.2 m/s)"
echo "  backward  - 뒤로 이동 (기본: -0.2 m/s)"
echo "  left      - 왼쪽으로 회전 (기본: 0.5 rad/s)"
echo "  right     - 오른쪽으로 회전 (기본: -0.5 rad/s)"
echo "  stop      - 정지"
echo "  move      - 지속적으로 앞으로 이동 (10Hz)"
echo "  status    - 상태 확인"
echo "  kill      - 모든 노드 종료"
echo ""

SPEED=${2:-0.2}  # 기본 속도

case "$1" in
    start)
        echo "로봇 노드 시작 중... (akm_cmd_vel=none)"
        pkill -f dlrobot_robot_node 2>/dev/null
        sleep 1
        ros2 run turn_on_dlrobot_robot dlrobot_robot_node --ros-args \
            -p usart_port_name:=/dev/ttyACM0 \
            -p serial_baud_rate:=115200 \
            -p akm_cmd_vel:=none &
        sleep 2
        echo "로봇 노드가 시작되었습니다!"
        ;;
    forward)
        echo "앞으로 이동... (속도: ${SPEED} m/s)"
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: ${SPEED}, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --rate 10 &
        echo "백그라운드에서 실행 중... (중지하려면: $0 stop)"
        ;;
    backward)
        echo "뒤로 이동... (속도: -${SPEED} m/s)"
        SPEED_NEG=$(echo "-${SPEED}" | bc)
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: ${SPEED_NEG}, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --rate 10 &
        echo "백그라운드에서 실행 중... (중지하려면: $0 stop)"
        ;;
    left)
        ANGULAR=${2:-0.5}
        echo "왼쪽으로 회전... (각속도: ${ANGULAR} rad/s)"
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: ${ANGULAR}}}" --rate 10 &
        echo "백그라운드에서 실행 중... (중지하려면: $0 stop)"
        ;;
    right)
        ANGULAR=${2:-0.5}
        ANGULAR_NEG=$(echo "-${ANGULAR}" | bc)
        echo "오른쪽으로 회전... (각속도: ${ANGULAR_NEG} rad/s)"
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: ${ANGULAR_NEG}}}" --rate 10 &
        echo "백그라운드에서 실행 중... (중지하려면: $0 stop)"
        ;;
    stop)
        echo "정지..."
        pkill -f "ros2 topic pub"
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --once
        echo "정지 완료!"
        ;;
    move)
        SPEED=${2:-0.2}
        echo "지속적으로 앞으로 이동... (속도: ${SPEED} m/s, 10Hz)"
        echo "Ctrl+C로 중지하세요"
        ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
            "{linear: {x: ${SPEED}, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --rate 10
        ;;
    status)
        echo "=== 로봇 상태 ==="
        echo "실행 중인 노드:"
        ps aux | grep -E "dlrobot_robot_node|ros2 topic pub" | grep -v grep || echo "  없음"
        echo ""
        echo "활성 토픽:"
        ros2 topic list 2>/dev/null | grep -E "cmd_vel|odom|imu|voltage" || echo "  없음"
        echo ""
        echo "최신 오도메트리 데이터:"
        timeout 1 ros2 topic echo /odom_combined --once 2>/dev/null | grep -A 5 "twist:" | head -10 || echo "  데이터 없음"
        echo ""
        echo "전압:"
        timeout 1 ros2 topic echo /PowerVoltage --once 2>/dev/null | grep "data:" || echo "  데이터 없음"
        ;;
    kill)
        echo "모든 로봇 노드 종료 중..."
        pkill -f "dlrobot_robot_node"
        pkill -f "ros2 topic pub"
        pkill -f "ros2 launch"
        echo "완료!"
        ;;
    *)
        echo "알 수 없는 명령: $1"
        echo "사용법: $0 [start|forward|backward|left|right|stop|move|status|kill] [속도]"
        exit 1
        ;;
esac
