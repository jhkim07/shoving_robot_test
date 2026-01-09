#!/usr/bin/env python3
"""
시리얼 통신 테스트 스크립트
로봇 제어 명령을 직접 시리얼 포트로 전송하여 테스트
"""

import serial
import time
import struct

# 시리얼 포트 설정
port = '/dev/ttyACM0'
baudrate = 115200

# 프로토콜 상수
FRAME_HEADER = 0x7B
FRAME_TAIL = 0x7D
SEND_DATA_SIZE = 11

def calculate_checksum(data, count):
    """BBC 체크섬 계산 (XOR)"""
    checksum = 0
    for i in range(count):
        checksum ^= data[i]
    return checksum

def send_velocity_command(ser, vx, vy, vz):
    """속도 명령 전송 (mm/s 단위)"""
    # 데이터 패킷 생성
    tx = bytearray(SEND_DATA_SIZE)
    
    tx[0] = FRAME_HEADER  # 프레임 헤더
    tx[1] = 0  # 예약
    tx[2] = 0  # 예약
    
    # X 속도 (mm/s, 16비트)
    vx_int = int(vx)
    tx[3] = (vx_int >> 8) & 0xFF  # 상위 바이트
    tx[4] = vx_int & 0xFF  # 하위 바이트
    
    # Y 속도 (mm/s, 16비트)
    vy_int = int(vy)
    tx[5] = (vy_int >> 8) & 0xFF
    tx[6] = vy_int & 0xFF
    
    # Z 각속도 (mrad/s, 16비트)
    vz_int = int(vz)
    tx[7] = (vz_int >> 8) & 0xFF
    tx[8] = vz_int & 0xFF
    
    # 체크섬
    tx[9] = calculate_checksum(tx, 9)
    
    # 프레임 테일
    tx[10] = FRAME_TAIL
    
    # 전송
    ser.write(tx)
    print(f"전송: {[hex(b) for b in tx]}")
    print(f"속도: vx={vx}mm/s, vy={vy}mm/s, vz={vz}mrad/s")

def main():
    try:
        # 시리얼 포트 열기
        ser = serial.Serial(port, baudrate, timeout=1)
        print(f"시리얼 포트 {port} 열기 성공!")
        time.sleep(2)  # 하위 컨트롤러 초기화 대기
        
        # 테스트: 앞으로 이동 (0.2 m/s = 200 mm/s)
        print("\n=== 테스트 1: 앞으로 이동 (200 mm/s) ===")
        send_velocity_command(ser, 200, 0, 0)
        time.sleep(3)
        
        # 정지
        print("\n=== 정지 ===")
        send_velocity_command(ser, 0, 0, 0)
        time.sleep(1)
        
        # 테스트: 뒤로 이동
        print("\n=== 테스트 2: 뒤로 이동 (-200 mm/s) ===")
        send_velocity_command(ser, -200, 0, 0)
        time.sleep(3)
        
        # 정지
        print("\n=== 정지 ===")
        send_velocity_command(ser, 0, 0, 0)
        
        ser.close()
        print("\n테스트 완료!")
        
    except serial.SerialException as e:
        print(f"시리얼 포트 오류: {e}")
    except Exception as e:
        print(f"오류: {e}")

if __name__ == '__main__':
    main()
