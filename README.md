# ROS2 Chassis Driver

ROS 2 기반 로봇 섀시 드라이버 패키지입니다.

## 📦 패키지 구성

### 메인 패키지
- **turn_on_dlrobot_robot**: 로봇 하드웨어와 ROS2를 연결하는 핵심 드라이버 패키지

### 의존성 패키지
- **ackermann_msgs-ros2**: 아커만 스티어링 로봇용 메시지 정의
- **dlrobot_robot_msg**: 커스텀 메시지 패키지
- **serial_ros2**: 시리얼 통신 라이브러리

## 🚀 빠른 시작

### 빌드
```bash
cd /home/jin/ros_ws/ROS2chassisdriver
colcon build
source install/setup.bash
```

### 로봇 시작
```bash
./start_robot.sh
```

### 로봇 제어
```bash
./control_robot.sh start      # 로봇 시작
./control_robot.sh forward    # 앞으로 이동
./control_robot.sh backward   # 뒤로 이동
./control_robot.sh left      # 왼쪽으로 회전
./control_robot.sh right     # 오른쪽으로 회전
./control_robot.sh stop      # 정지
./control_robot.sh status    # 상태 확인
./control_robot.sh kill      # 종료
```

## 📚 문서

- [프로젝트 구조 설명](PROJECT_STRUCTURE.md)
- [로봇 제어 가이드](README_CONTROL.md)

## 🔧 주요 기능

- 시리얼 통신을 통한 하드웨어 제어
- 오도메트리 계산 및 발행
- IMU 데이터 처리 및 자세 추정
- 아커만 스티어링 지원
- 차동 구동 모드 지원

## 📝 라이선스

이 프로젝트의 라이선스 정보는 각 패키지의 LICENSE 파일을 참조하세요.
