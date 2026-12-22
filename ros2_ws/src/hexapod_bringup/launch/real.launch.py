"""Real robot stack: servo board via ros2_control, locomotion_node, keyboard or
Xbox gamepad teleop and, optionally, the Pico IMU and RViz. Runs on any Ubuntu 24.04 + Jazzy
machine the boards are plugged into (first tests: the development laptop;
later: the RPi5 on the robot, with use_rviz:=false).

    ros2 launch hexapod_bringup real.launch.py servo_port:=/dev/ttyACM0
    ros2 launch hexapod_bringup real.launch.py servo_port:=/dev/ttyACM0 use_imu:=true imu_port:=...

Keyboard teleop (default) needs its own terminal, so it is not started here:

    ros2 run hexapod_locomotion teleop_keyboard --ros-args \
        -p min_stance_height_m:=0.085 -p speed_fraction:=0.3

Movement keys latch until space; quitting it (x) sends a stop. use_joy:=true starts
the Xbox gamepad teleop instead (hold LB to move).

Before the first run: calibrate every joint with
`ros2 run hexapod_hardware servo_calibrate.py` (hexapod_hardware/README.md) and
start with the robot on a stand.

use_rviz:=true opens RViz on this machine (shows the *commanded* pose: the board
has no feedback). On the RPi5, run RViz on another machine with the same
ROS_DOMAIN_ID instead.

With use_imu:=true a static transform body_link -> imu_link is published (the URDF
here is built with use_sensors:=false, so it has no imu_link), and state_estimator_node
gets the same imu_rpy as mount_rpy, so /state/attitude is the body's tilt, not the
board's. imu_xyz defaults to hexapod_params.xacro; imu_rpy defaults to REAL_IMU_RPY
(the measured mounting of the real board; Gazebo keeps the xacro's 0 0 0). Override
with e.g.  imu_rpy:="0 0 1.5708"  (roll pitch yaw, rad).
"""
import os
import re

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, RegisterEventHandler, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

# Reach limits of the real robot (calibration 11 Dec 2026): the femur hits the frame
# at +75 deg (knee up), so calibration.yaml stops it at +70 deg. With the planner's
# feet, a body lower than ~85 mm or a step higher than ~35 mm asks the femur for more
# than that (80 mm / 20 mm step -> 70 deg, 70 mm -> 82 deg, 100 mm / 50 mm -> 79 deg)
# and the hardware plugin would clamp it, so the feet would not follow the plan.
# 85 mm / 35 mm keeps the femur at <= ~65 deg. Simulation and gait.yaml keep 70-135 mm.
REAL_MIN_STANCE_HEIGHT_M = 0.085
REAL_MAX_STEP_HEIGHT_M = 0.035

# How the Pico IMU board sits on the real body (measured 15 Dec 2026, robot standing on a
# near-level floor, read before and after turning it 180 deg to cancel the floor slope):
# axes match body_link (+x front, +y left, +z up: lifting the front raised ax, the left
# side raised ay) and the board itself is tilted roll -4.5 deg, pitch -5.0 deg (the
# user confirmed the board, not the body, is tilted). Real robot only: the xacro's
# imu_rpy (Gazebo) stays 0 0 0.
REAL_IMU_RPY = "-0.0785 -0.0873 0.0"


def _xacro_property(name, default):
    """Value of <xacro:property name=...> in hexapod_params.xacro (the URDF's own IMU pose)."""
    path = os.path.join(get_package_share_directory("hexapod_description"), "urdf", "hexapod_params.xacro")
    with open(path) as f:
        m = re.search(r'<xacro:property\s+name="%s"\s+value="([^"]*)"' % re.escape(name), f.read())
    return m.group(1) if m else default


def _imu_nodes(context):
    """body_link -> imu_link and state_estimator_node, both from the imu_xyz / imu_rpy arguments."""
    def three(arg):
        vals = LaunchConfiguration(arg).perform(context).split()
        if len(vals) != 3:
            raise ValueError(f"{arg} needs 3 numbers, got {vals!r}")
        return [str(float(v)) for v in vals]
    x, y, z = three("imu_xyz")
    roll, pitch, yaw = three("imu_rpy")
    return [Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        name="imu_static_tf",
        arguments=["--frame-id", "body_link", "--child-frame-id", "imu_link",
                   "--x", x, "--y", y, "--z", z, "--roll", roll, "--pitch", pitch, "--yaw", yaw],
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
    ), Node(
        package="hexapod_state_estimation",
        executable="state_estimator_node",
        # publish_body_imu: /imu/body = orientation in body_link, heading zeroed at start
        # (RViz: Imu display on /imu/body; re-zero with ros2 service call
        # /state_estimator_node/zero_yaw std_srvs/srv/Trigger).
        parameters=[{"mount_rpy": [float(roll), float(pitch), float(yaw)], "publish_body_imu": True}],
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
        emulate_tty=True,
    )]


def check_gait_config(context):
    """Stop the launch if gait_config is missing: ROS only warns and walks on the node's defaults."""
    name = LaunchConfiguration("gait_config").perform(context)
    path = os.path.join(get_package_share_directory("hexapod_locomotion"), "config", name)
    if not os.path.isfile(path):
        raise RuntimeError(f"gait_config: {path} not found (new file? run scripts/build.sh)")
    return []


def generate_launch_description():
    args = [
        DeclareLaunchArgument("servo_port", default_value="/dev/ttyUSB0",
                              description="UART device of the 24-channel servo board"),
        DeclareLaunchArgument(
            "calibration_file",
            default_value=PathJoinSubstitution([FindPackageShare("hexapod_hardware"), "config", "calibration.yaml"]),
            description="servo calibration written by servo_calibrate.py"),
        # 3.3 rad/s = 0.9 x the servo's 3.65 rad/s at 6 V: the gait design limit
        # (gait.yaml). Tripod at 100 % (0.10 m/s) peaks at ~3.2 rad/s, so the
        # earlier 2.0 clipped the stride at top speed (12 Dec 2026).
        DeclareLaunchArgument("max_velocity", default_value="3.3",
                              description="per-joint slew limit in HexapodSystem (rad/s)"),
        DeclareLaunchArgument("initial_gait", default_value="tripod", description="tripod | ripple | wave"),
        DeclareLaunchArgument("gait_config", default_value="gait.yaml",
                              description="hexapod_locomotion/config file: gait.yaml | gait_stride80.yaml | gait_stride100.yaml "
                                          "| gait_fast90.yaml (80 / 100 / 90 mm strides, the coxa turns further; try it with the robot lifted first)"),
        DeclareLaunchArgument("use_joy", default_value="false",
                              description="start joy_node + teleop_joy (default: keyboard teleop in its own terminal)"),
        DeclareLaunchArgument("joy_device_id", default_value="0"),
        DeclareLaunchArgument("speed_fraction", default_value="0.3",
                              description="starting gamepad speed as a fraction of the gait limits"),
        DeclareLaunchArgument("use_imu", default_value="false",
                              description="Pico IMU -> Madgwick -> /imu/data -> state_estimator (/state/attitude)"),
        DeclareLaunchArgument("imu_port", default_value="/dev/ttyACM0"),
        DeclareLaunchArgument("imu_xyz", default_value=_xacro_property("imu_xyz", "0 0 0"),
                              description="IMU position in body_link (m), default from hexapod_params.xacro"),
        DeclareLaunchArgument("imu_rpy", default_value=REAL_IMU_RPY,
                              description="IMU board mounting roll pitch yaw in body_link (rad), measured on the real robot"),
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
            PathJoinSubstitution([FindPackageShare("hexapod_locomotion"), "config", LaunchConfiguration("gait_config")]),
            {"initial_gait": LaunchConfiguration("initial_gait"),
             "min_stance_height_m": REAL_MIN_STANCE_HEIGHT_M,
             "max_step_height_m": REAL_MAX_STEP_HEIGHT_M},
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
             "speed_fraction": ParameterValue(LaunchConfiguration("speed_fraction"), value_type=float),
             "min_stance_height_m": REAL_MIN_STANCE_HEIGHT_M},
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
        # publish_tf off: body_link -> imu_link comes from imu_static_tf (_imu_nodes)
        # (the URDF here has no imu_link: use_sensors:=false).
        parameters=[{"use_mag": False, "world_frame": "enu", "publish_tf": False}],
        remappings=[("imu/data_raw", "/imu/data_raw"), ("imu/mag", "/imu/mag"), ("imu/data", "/imu/data")],
        condition=IfCondition(LaunchConfiguration("use_imu")),
        output="screen",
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
        OpaqueFunction(function=check_gait_config),
        SetEnvironmentVariable("HEXAPOD_GAIT_CONFIG", LaunchConfiguration("gait_config")),   # gait_selector
        robot_state_publisher, control_node, spawner, start_locomotion,
        joy, teleop, imu, imu_filter, OpaqueFunction(function=_imu_nodes), rviz,
    ])
