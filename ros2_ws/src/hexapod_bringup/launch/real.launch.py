"""Real robot stack: servo board via ros2_control, locomotion_node, Xbox gamepad
teleop and, optionally, the Pico IMU and RViz. Runs on any Ubuntu 24.04 + Jazzy
machine the boards are plugged into (first tests: the development laptop;
later: the RPi5 on the robot, with use_rviz:=false).

    ros2 launch hexapod_bringup real.launch.py
    ros2 launch hexapod_bringup real.launch.py servo_port:=/dev/ttyUSB0 use_imu:=true

Before the first run: calibrate every joint with
`ros2 run hexapod_hardware servo_calibrate.py` (hexapod_hardware/README.md) and
start with the robot on a stand. Hold LB on the gamepad to move.

use_rviz:=true opens RViz on this machine (shows the *commanded* pose: the board
has no feedback). On the RPi5, run RViz on another machine with the same
ROS_DOMAIN_ID instead.
"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    args = [
        DeclareLaunchArgument("servo_port", default_value="/dev/ttyUSB0",
                              description="UART device of the 24-channel servo board"),
        DeclareLaunchArgument(
            "calibration_file",
            default_value=PathJoinSubstitution([FindPackageShare("hexapod_hardware"), "config", "calibration.yaml"]),
            description="servo calibration written by servo_calibrate.py"),
        DeclareLaunchArgument("max_velocity", default_value="2.0",
                              description="per-joint slew limit in HexapodSystem (rad/s)"),
        DeclareLaunchArgument("initial_gait", default_value="tripod", description="tripod | ripple | wave"),
        DeclareLaunchArgument("use_joy", default_value="true", description="start joy_node + teleop_joy"),
        DeclareLaunchArgument("joy_device_id", default_value="0"),
        DeclareLaunchArgument("speed_fraction", default_value="0.3",
                              description="starting gamepad speed as a fraction of the gait limits"),
        DeclareLaunchArgument("use_imu", default_value="false",
                              description="Pico IMU -> Madgwick -> /imu/data -> state_estimator (/state/attitude)"),
        DeclareLaunchArgument("imu_port", default_value="/dev/ttyACM0"),
        DeclareLaunchArgument("use_rviz", default_value="false", description="open RViz on this machine"),
    ]

    model = PathJoinSubstitution([FindPackageShare("hexapod_description"), "urdf", "hexapod.urdf.xacro"])
    description = ParameterValue(
        Command([
            FindExecutable(name="xacro"), " ", model,
            " use_sim:=false use_hardware:=true use_sensors:=false",
            " hw_port:=", LaunchConfiguration("servo_port"),
            " hw_calibration_file:=", LaunchConfiguration("calibration_file"),
            " hw_max_velocity:=", LaunchConfiguration("max_velocity"),
        ]),
        value_type=str,
    )
    controllers_file = PathJoinSubstitution([FindPackageShare("hexapod_bringup"), "config", "controllers_real.yaml"])

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": description}],
        output="screen",
    )

    # Gets robot_description from robot_state_publisher's /robot_description topic.
    control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[controllers_file],
        output="screen",
        emulate_tty=True,
    )

    spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster", "hexapod_controller",
            "--controller-manager", "/controller_manager",
            "--controller-manager-timeout", "30",
            "--activate-as-group",
        ],
        output="screen",
    )

    locomotion = Node(
        package="hexapod_locomotion",
        executable="locomotion_node",
        parameters=[
            PathJoinSubstitution([FindPackageShare("hexapod_locomotion"), "config", "gait.yaml"]),
            {"initial_gait": LaunchConfiguration("initial_gait")},
        ],
        output="screen",
        emulate_tty=True,  # line-buffered Python logs (see sim.launch.py)
    )
    # Start walking logic only once the controllers are active.
    start_locomotion = RegisterEventHandler(OnProcessExit(target_action=spawner, on_exit=[locomotion]))

    joy = Node(
        package="joy",
        executable="joy_node",
        parameters=[{"device_id": LaunchConfiguration("joy_device_id"), "deadzone": 0.0,
                     "autorepeat_rate": 20.0}],
        condition=IfCondition(LaunchConfiguration("use_joy")),
        output="screen",
    )
    teleop = Node(
        package="hexapod_locomotion",
        executable="teleop_joy",
        parameters=[
            {"initial_gait": LaunchConfiguration("initial_gait"),
             "speed_fraction": ParameterValue(LaunchConfiguration("speed_fraction"), value_type=float)},
        ],
        condition=IfCondition(LaunchConfiguration("use_joy")),
        output="screen",
        emulate_tty=True,
    )

    imu = Node(
        package="hexapod_hardware",
        executable="pico_imu_node.py",
        name="pico_imu",
        parameters=[{"port": LaunchConfiguration("imu_port"), "frame_id": "imu_link"}],
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
        emulate_tty=True,
    )
    imu_filter = Node(
        package="imu_filter_madgwick",
        executable="imu_filter_madgwick_node",
        name="imu_filter",
        # publish_tf off: imu_link already hangs off body_link in the URDF tree.
        parameters=[{"use_mag": False, "world_frame": "enu", "publish_tf": False}],
        remappings=[("imu/data_raw", "/imu/data_raw"), ("imu/mag", "/imu/mag"), ("imu/data", "/imu/data")],
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
    )
    state_estimator = Node(
        package="hexapod_state_estimation",
        executable="state_estimator_node",
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
        emulate_tty=True,
    )

    rviz = Node(
        package="rviz2",
        executable="rviz2",
        arguments=["-d", PathJoinSubstitution(
            [FindPackageShare("hexapod_description"), "rviz", "display.rviz"])],
        condition=IfCondition(LaunchConfiguration("use_rviz")),
        output="screen",
    )

    return LaunchDescription(args + [
        robot_state_publisher, control_node, spawner, start_locomotion,
        joy, teleop, imu, imu_filter, state_estimator, rviz,
    ])
