"""Real robot on the RPi 5: real.launch.py with the RPi 5 wiring filled in.

    servo board : UART0 TX GPIO14 (pin 8) -> /dev/hexapod_servo (= /dev/ttyAMA0)
    IMU         : Pico 2W over USB        -> /dev/hexapod_imu (udev, rpi5_setup/)

    ros2 launch hexapod_bringup rpi5.launch.py
    ros2 launch hexapod_bringup rpi5.launch.py use_imu:=false     # without the Pico

Every other real.launch.py argument (max_velocity, initial_gait, use_joy, ...)
passes through. RViz is off: run it on the laptop with the same ROS_DOMAIN_ID.
Keyboard teleop still runs in its own terminal (see real.launch.py).
"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    args = [
        DeclareLaunchArgument("servo_port", default_value="/dev/hexapod_servo"),
        DeclareLaunchArgument("use_imu", default_value="true"),
        DeclareLaunchArgument("imu_port", default_value="/dev/hexapod_imu"),
        DeclareLaunchArgument("use_rviz", default_value="false"),
        DeclareLaunchArgument("gait_config", default_value="gait.yaml",
                              description="gait.yaml | gait_stride80.yaml | gait_stride100.yaml | "
                                          "gait_fast90.yaml (80 / 100 / 90 mm strides)"),
    ]
    real = IncludeLaunchDescription(
        PathJoinSubstitution([FindPackageShare("hexapod_bringup"), "launch", "real.launch.py"]),
        launch_arguments={
            "servo_port": LaunchConfiguration("servo_port"),
            "use_imu": LaunchConfiguration("use_imu"),
            "imu_port": LaunchConfiguration("imu_port"),
            "use_rviz": LaunchConfiguration("use_rviz"),
            "gait_config": LaunchConfiguration("gait_config"),
        }.items(),
    )
    return LaunchDescription(args + [real])
