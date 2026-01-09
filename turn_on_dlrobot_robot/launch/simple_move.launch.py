from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # 파라미터 선언
    forward_speed_arg = DeclareLaunchArgument(
        'forward_speed',
        default_value='0.2',
        description='앞으로 가는 속도 (m/s)'
    )
    
    backward_speed_arg = DeclareLaunchArgument(
        'backward_speed',
        default_value='-0.2',
        description='뒤로 가는 속도 (m/s)'
    )
    
    move_duration_arg = DeclareLaunchArgument(
        'move_duration',
        default_value='3.0',
        description='각 방향으로 이동하는 시간 (초)'
    )
    
    stop_duration_arg = DeclareLaunchArgument(
        'stop_duration',
        default_value='1.0',
        description='정지 시간 (초)'
    )
    
    # 앞뒤 이동 노드
    simple_move_node = Node(
        package='turn_on_dlrobot_robot',
        executable='simple_move.py',
        name='simple_move',
        output='screen',
        parameters=[{
            'forward_speed': LaunchConfiguration('forward_speed'),
            'backward_speed': LaunchConfiguration('backward_speed'),
            'move_duration': LaunchConfiguration('move_duration'),
            'stop_duration': LaunchConfiguration('stop_duration'),
        }]
    )
    
    return LaunchDescription([
        forward_speed_arg,
        backward_speed_arg,
        move_duration_arg,
        stop_duration_arg,
        simple_move_node,
    ])

