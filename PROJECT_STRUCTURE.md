# DLROBOT ROS2 프로젝트 구조 설명

## 📁 프로젝트 루트 디렉토리

```
ROS2chassisdriver/
├── depend/              # 의존성 패키지
├── turn_on_dlrobot_robot/  # 메인 패키지
├── build/               # 빌드 결과물 (자동 생성)
├── install/             # 설치 결과물 (자동 생성)
├── log/                 # 빌드 로그 (자동 생성)
├── *.sh                 # 제어 스크립트들
└── *.md                 # 문서 파일들
```

---

## 📦 주요 패키지

### 1. `turn_on_dlrobot_robot/` - 메인 패키지

로봇 하드웨어와 ROS2를 연결하는 핵심 드라이버 패키지입니다.

#### 📂 `src/` - C++ 소스 코드
- **`dlrobot_robot.cpp`** ⭐ 핵심 파일
  - 메인 노드 구현
  - 시리얼 통신 처리
  - 하위 컨트롤러와 데이터 송수신
  - 오도메트리 계산 및 발행
  - IMU 데이터 처리
  - 속도 명령 수신 및 전송

- **`Quaternion_Solution.cpp`**
  - IMU 데이터를 쿼터니언으로 변환
  - Mahony 필터 기반 자세 추정
  - 가속도계와 자이로 데이터 융합

- **`cpp_parameters_node.cpp`**
  - 파라미터 테스트 노드 (예제)

#### 📂 `include/turn_on_dlrobot_robot/` - 헤더 파일
- **`dlrobot_robot.h`** ⭐
  - 클래스 정의 및 데이터 구조체
  - 시리얼 통신 프로토콜 상수
  - Publisher/Subscriber 선언

- **`Quaternion_Solution.h`**
  - 쿼터니언 계산 함수 선언

#### 📂 `scripts/` - Python 스크립트
- **`simple_move.py`** ⭐
  - 테스트용 간단한 이동 노드
  - 앞뒤 이동 자동화
  - 상태 머신 기반 제어

- **`cmd_vel_to_ackermann_drive.py`**
  - `cmd_vel` (Twist) → `ackermann_cmd` 변환
  - 아커만 스티어링 로봇용

- **`simple_move_basic.py`**
  - 기본 버전 이동 스크립트

#### 📂 `launch/` - 런치 파일
- **`tank.launch.py`** ⭐
  - 일반 차동 구동 / 아커만 모드 선택
  - `akmcar` 파라미터로 모드 전환

- **`test_robot.launch.py`**
  - 테스트용 런치 파일
  - 로봇 노드 + simple_move 노드 함께 실행

- **`simple_move.launch.py`**
  - simple_move 노드만 실행

#### 📂 `msg/` - 커스텀 메시지
- **`Position.msg`**
  - 위치 정보 메시지 정의

#### 📂 `config/` - 설정 파일
- (현재 비어있음, 향후 파라미터 파일 추가 가능)

#### 📄 기타 중요 파일
- **`package.xml`** ⭐
  - 패키지 메타데이터
  - 의존성 정의

- **`CMakeLists.txt`** ⭐
  - 빌드 설정
  - 실행 파일 및 라이브러리 정의
  - 의존성 패키지 찾기

- **`dlrobot_udev.sh`**
  - udev 규칙 설정 스크립트
  - USB 디바이스 심볼릭 링크 생성

---

### 2. `depend/` - 의존성 패키지

#### 📦 `ackermann_msgs-ros2/`
- 아커만 스티어링 로봇용 메시지 정의
- `AckermannDrive.msg`, `AckermannDriveStamped.msg`

#### 📦 `dlrobot_robot_msg/`
- 커스텀 메시지 패키지
- `Data.msg`: x, y, z 좌표 데이터

#### 📦 `serial_ros2/`
- 시리얼 통신 라이브러리
- 크로스 플랫폼 지원 (Linux/Windows)
- `serial.h`: 시리얼 포트 클래스

---

## 🛠️ 제어 스크립트 (루트 디렉토리)

### ⭐ `start_robot.sh`
- 로봇 노드 시작 스크립트
- 올바른 파라미터로 자동 설정
- 시리얼 포트 `/dev/ttyACM0` 연결

### ⭐ `control_robot.sh`
- 로봇 제어 스크립트
- 명령어: start, forward, backward, left, right, stop, status, kill
- 가장 편리한 제어 방법

### ⭐ `clean_start.sh`
- 깨끗하게 시작하는 스크립트
- 기존 프로세스 자동 정리
- 시리얼 포트 확인 후 시작

### `debug_robot.sh`
- 로봇 상태 진단 스크립트
- 문제 해결용

### `test_serial.py`
- 시리얼 통신 테스트 스크립트
- 직접 시리얼 포트로 명령 전송

---

## 📚 문서 파일

### `README_CONTROL.md` ⭐
- 로봇 제어 가이드
- 사용법 및 예시
- 문제 해결 방법

### `PROJECT_STRUCTURE.md` (이 파일)
- 프로젝트 구조 설명
- 각 파일의 역할

---

## 🔧 빌드 시스템 디렉토리

### `build/`
- 컴파일 중간 파일
- CMake 캐시
- **자동 생성됨, 수정 불필요**

### `install/`
- 빌드된 실행 파일
- 라이브러리
- 런치 파일
- **`source install/setup.bash`로 사용**

### `log/`
- 빌드 로그
- **자동 생성됨**

---

## 🔑 핵심 파일 요약

### 가장 중요한 파일들:

1. **`turn_on_dlrobot_robot/src/dlrobot_robot.cpp`**
   - 로봇 제어의 핵심 로직

2. **`turn_on_dlrobot_robot/include/turn_on_dlrobot_robot/dlrobot_robot.h`**
   - 데이터 구조 및 인터페이스 정의

3. **`start_robot.sh`**
   - 로봇 시작

4. **`control_robot.sh`**
   - 로봇 제어

5. **`turn_on_dlrobot_robot/CMakeLists.txt`**
   - 빌드 설정

6. **`turn_on_dlrobot_robot/package.xml`**
   - 패키지 정보 및 의존성

---

## 📋 파일별 역할 요약

| 파일/폴더 | 역할 | 중요도 |
|----------|------|--------|
| `dlrobot_robot.cpp` | 메인 노드 로직 | ⭐⭐⭐ |
| `dlrobot_robot.h` | 헤더 파일 | ⭐⭐⭐ |
| `Quaternion_Solution.cpp` | IMU 자세 계산 | ⭐⭐ |
| `start_robot.sh` | 로봇 시작 | ⭐⭐⭐ |
| `control_robot.sh` | 로봇 제어 | ⭐⭐⭐ |
| `tank.launch.py` | 런치 파일 | ⭐⭐ |
| `simple_move.py` | 테스트 스크립트 | ⭐ |
| `CMakeLists.txt` | 빌드 설정 | ⭐⭐ |
| `package.xml` | 패키지 정보 | ⭐⭐ |

---

## 🚀 사용 흐름

1. **빌드**: `colcon build`
2. **시작**: `./start_robot.sh`
3. **제어**: `./control_robot.sh forward`
4. **모니터링**: `ros2 topic echo /odom_combined`
5. **종료**: `./control_robot.sh kill`
