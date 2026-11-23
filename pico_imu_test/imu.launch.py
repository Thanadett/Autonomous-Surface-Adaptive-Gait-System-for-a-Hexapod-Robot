import os
from launch import LaunchDescription
from launch.conditions import IfCondition
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

HERE = os.path.dirname(os.path.abspath(__file__))


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('port', default_value='/dev/ttyACM0'),
        DeclareLaunchArgument('use_mag', default_value='false'),   # true = yaw อ้างอิงเข็มทิศ (ต้อง calibrate mag)
        DeclareLaunchArgument('rviz', default_value='true'),

        Node(executable='python3', arguments=[os.path.join(HERE, 'imu_node.py')],
             name='pico_imu', output='screen',
             parameters=[{'port': LaunchConfiguration('port'), 'frame_id': 'imu_link'}]),

        Node(package='imu_filter_madgwick', executable='imu_filter_madgwick_node',
             name='imu_filter', output='screen',
             parameters=[{'use_mag': LaunchConfiguration('use_mag'),
                          'world_frame': 'enu',
                          'publish_tf': True,
                          'fixed_frame': 'world',
                          'publish_debug_topics': False}],
             remappings=[('imu/data_raw', '/imu/data_raw'), ('imu/mag', '/imu/mag'),
                         ('imu/data', '/imu/data')]),

        Node(package='rviz2', executable='rviz2', name='rviz2',
             arguments=['-d', os.path.join(HERE, 'imu.rviz')],
             condition=IfCondition(LaunchConfiguration('rviz'))),
    ])
