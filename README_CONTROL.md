# DLROBOT 로봇 제어 가이드

## 빠른 시작

### 1단계: 로봇 시작

```bash
cd /home/jin/ros_ws/ROS2chassisdriver
./start_robot.sh
```

또는

```bash
cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash
ros2 run turn_on_dlrobot_robot dlrobot_robot_node --ros-args \
    -p usart_port_name:=/dev/ttyACM0 \
    -p serial_baud_rate:=115200 \
    -p akm_cmd_vel:=none
```

### 2단계: 로봇 움직이기

#### 방법 1: 제어 스크립트 사용 (가장 쉬움)

```bash
cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

# 앞으로 이동 (기본 0.2 m/s)
./control_robot.sh forward

# 더 빠르게 (0.5 m/s)
./control_robot.sh forward 0.5

# 뒤로 이동
./control_robot.sh backward

# 왼쪽 회전
./control_robot.sh left

# 오른쪽 회전
./control_robot.sh right

# 정지
./control_robot.sh stop
```

#### 방법 2: 직접 명령 사용

```bash
cd /home/jin/ros_ws/ROS2chassisdriver
source install/setup.bash

# 앞으로 이동 (10Hz로 지속 발행)
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.2, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --rate 10

# 정지하려면 Ctrl+C 후:
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --once
```

## 상세 가이드

### 로봇 시작 스크립트

**파일**: `start_robot.sh`

**기능**:
- 기존 노드 종료
- 올바른 파라미터로 로봇 노드 시작
- 시리얼 포트 `/dev/ttyACM0` 연결

**사용법**:
```bash
./start_robot.sh
```

### 로봇 제어 스크립트

**파일**: `control_robot.sh`

**사용 가능한 명령어**:

| 명령어 | 설명 | 예시 |
|--------|------|------|
| `start` | 로봇 노드 시작 | `./control_robot.sh start` |
| `forward` | 앞으로 이동 | `./control_robot.sh forward 0.3` |
| `backward` | 뒤로 이동 | `./control_robot.sh backward` |
| `left` | 왼쪽 회전 | `./control_robot.sh left 0.5` |
| `right` | 오른쪽 회전 | `./control_robot.sh right` |
| `stop` | 정지 | `./control_robot.sh stop` |
| `move` | 지속 이동 | `./control_robot.sh move 0.2` |
| `status` | 상태 확인 | `./control_robot.sh status` |
| `kill` | 모든 노드 종료 | `./control_robot.sh kill` |

### 상태 모니터링

```bash
# 오도메트리 확인
ros2 topic echo /odom_combined

# IMU 데이터 확인
ros2 topic echo /mobile_base/sensors/imu_data

# 전압 확인
ros2 topic echo /PowerVoltage

# 활성 토픽 목록
ros2 topic list
```

### 종료

```bash
# 정지 명령 전송
./control_robot.sh stop

# 모든 노드 종료
./control_robot.sh kill
```

## 중요 사항

1. **akm_cmd_vel=none 필수**: 이 설정이 없으면 `/cmd_vel` 명령이 작동하지 않습니다.
2. **지속적인 명령 발행**: `--once` 대신 `--rate 10`을 사용하여 지속적으로 명령을 보내야 합니다.
3. **시리얼 포트**: 기본값은 `/dev/ttyACM0`입니다.

## 문제 해결

### 로봇이 움직이지 않을 때

1. 로봇 노드가 실행 중인지 확인:
   ```bash
   ps aux | grep dlrobot_robot_node
   ```

2. 상태 확인:
   ```bash
   ./control_robot.sh status
   ```

3. 하위 컨트롤러 전원 확인

4. 시리얼 케이블 연결 확인
