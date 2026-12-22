"""Full simulation stack: Gazebo, robot spawn, ros2_control, sensor bridge,
and locomotion_node. This is the P1 "walk in Gazebo" launch entry point --
`ros2 launch hexapod_bringup sim.launch.py`.
"""
import json
import os
import tempfile

import yaml
from ament_index_python.packages import get_package_share_directory
from hexapod_locomotion import hw_params
from launch import LaunchDescription
from launch.actions import (SetEnvironmentVariable, DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, RegisterEventHandler,
                            SetLaunchConfiguration)
from launch.conditions import IfCondition, UnlessCondition
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def apply_hw_set(context):
    """hw_set + hw_overrides -> the launch configurations used below (names starting hw_)."""
    config_dir = os.path.join(get_package_share_directory("hexapod_bringup"), "config")
    real = LaunchConfiguration("real_constraints").perform(context).lower() == "true"
    name = LaunchConfiguration("hw_set").perform(context)
    overrides = yaml.safe_load(LaunchConfiguration("hw_overrides").perform(context) or "{}") or {}
    if not real and (name != "hw_v1" or overrides):
        raise RuntimeError("hw_set / hw_overrides need real_constraints:=true")
    with open(os.path.join(config_dir, "hw_sets.yaml"), encoding="utf-8") as handle:
        params = hw_params.resolve(yaml.safe_load(handle), name, overrides)
    controllers = os.path.join(config_dir, "controllers_sim_real.yaml" if real else "controllers.yaml")
    if real:
        with open(controllers, encoding="utf-8") as handle:
            content = yaml.safe_load(handle)
        loop = content["gz_ros_control"]["ros__parameters"]
        gain = hw_params.position_gain(params)
        if loop["position_proportional_gain"] != gain:
            loop["position_proportional_gain"] = gain
            with tempfile.NamedTemporaryFile("w", prefix="controllers_sim_", suffix=".yaml", delete=False) as handle:
                yaml.safe_dump(content, handle)
                controllers = handle.name
    xacro_args = f"servo_effort:={params['servo_effort_nm']} servo_velocity:={params['servo_velocity_rad_s']}"
    for joint in ("coxa", "femur", "tibia"):
        lower, upper = params[f"{joint}_deg"]
        xacro_args += f" {joint}_lower_deg:={lower} {joint}_upper_deg:={upper}"
    xacro_args += f" mass_delta:={params.get('mass_delta_kg', 0.0)} com_x_shift:={params.get('com_x_shift_m', 0.0)}"
    label = name + ("+" + ",".join(f"{k}={v}" for k, v in sorted(overrides.items())) if overrides else "")
    values = {
        "hw_controllers": controllers, "hw_xacro_args": xacro_args,
        "hw_label": label if real else "ideal", "hw_json": json.dumps(params if real else {}, sort_keys=True),
        "hw_min_stance": params["min_stance_m"], "hw_max_step": params["max_step_m"],
        "hw_slew": params["slew_rad_s"], "hw_delay": params["delay_ticks"],
    }
    return [SetLaunchConfiguration(key, str(value)) for key, value in values.items()]


def check_gait_config(context):
    """Stop the launch if gait_config is missing: ROS only warns and walks on the node's defaults."""
    name = LaunchConfiguration("gait_config").perform(context)
    path = os.path.join(get_package_share_directory("hexapod_locomotion"), "config", name)
    if not os.path.isfile(path):
        raise RuntimeError(f"gait_config: {path} not found (new file? run scripts/build.sh)")
    if not LaunchConfiguration("swing_profile").perform(context):
        with open(path, encoding="utf-8") as handle:
            params = yaml.safe_load(handle)["locomotion_node"]["ros__parameters"]
        return [SetLaunchConfiguration("swing_profile", params.get("swing_profile", "matched_quintic"))]
    return []


def generate_launch_description():
    world_arg = DeclareLaunchArgument(
        "world",
        default_value="hexapod_training_course.sdf",
        description="World file in hexapod_simulation/worlds to load",
    )
    gait_arg = DeclareLaunchArgument(
        "initial_gait", default_value="tripod", description="tripod | ripple | wave"
    )
    swing_arg = DeclareLaunchArgument(
        "swing_profile", default_value="",
        description="default: the one in gait_config; matched_quintic | matched_flat | rectangular | trapezoidal | sinusoidal | cycloid | bezier",
    )
    camera_arg = DeclareLaunchArgument(
        "use_camera", default_value="true",
        description="false: no depth-camera rendering (faster; E2/E3 runs), also skips the point-cloud nodes",
    )
    camera_visual_arg = DeclareLaunchArgument(
        "camera_visual", default_value="true",
        description="false: hide the depth-camera box (visual only; for figure screenshots)",
    )
    x_arg = DeclareLaunchArgument("spawn_x", default_value="-5.45")
    y_arg = DeclareLaunchArgument("spawn_y", default_value="-1.4")
    real_arg = DeclareLaunchArgument(
        "real_constraints", default_value="false",
        description="true: simulate under the real robot's constraints (S-series, 15 Dec 2026) - joint "
                    "ranges from calibration.yaml, body >= 85 mm, step <= 35 mm, 50 Hz control, "
                    "servo slew 3.3 rad/s + one-cycle command delay (controllers_sim_real.yaml)",
    )
    hw_set_arg = DeclareLaunchArgument(
        "hw_set", default_value="hw_v1",
        description="hardware parameter set of config/hw_sets.yaml (real_constraints:=true only): hw_v1 | hw_v2_est",
    )
    hw_overrides_arg = DeclareLaunchArgument(
        "hw_overrides", default_value="",
        description="single values on top of hw_set, YAML: \"{servo_tau_s: 0.1}\" (sensitivity runs)",
    )
    gait_config_arg = DeclareLaunchArgument(
        "gait_config", default_value="gait.yaml",
        description="hexapod_locomotion/config file: gait.yaml | gait_stride80.yaml | gait_stride100.yaml (long strides) | "
                    "gait_fast90.yaml (long and faster)",
    )
    headless_arg = DeclareLaunchArgument(
        "headless", default_value="false", description="true: Gazebo server only (no GUI window)")
    ai_arg = DeclareLaunchArgument(
        "ai_pipeline", default_value="false",
        description="true: AI pipeline (18 Dec 2026) - terrain_estimator_node (depth plane fit -> "
                    "/terrain_features, needs use_camera:=true) + gait_selector_node (AUTO decisions)",
    )
    model_arg = DeclareLaunchArgument(
        "model_path", default_value="",
        description="gait_selector_node model (.npz from ai_train); empty = rule-based gait only",
    )
    rviz_arg = DeclareLaunchArgument(
        "use_rviz", default_value="true", description="Also open RViz alongside Gazebo"
    )

    model = PathJoinSubstitution(
        [FindPackageShare("hexapod_description"), "urdf", "hexapod.urdf.xacro"]
    )
    # Wrap explicitly as a string parameter: ROS 2 Jazzy's launch_ros tries to
    # YAML-parse an unwrapped Command() substitution result, which fails on
    # the XML robot_description string (this is the "Unable to parse the
    # value of parameter robot_description as yaml" error).
    # use_sim:=true selects gz_ros2_control + the Gazebo sensor/odometry plugins
    # (hexapod_description defaults to mock hardware). controllers_file points
    # gz_ros2_control at this package's controllers.yaml (hexapod_controller,
    # which locomotion_node publishes to) instead of hexapod_description's own.
    controllers = LaunchConfiguration("hw_controllers")
    description = ParameterValue(
        Command([
            FindExecutable(name="xacro"), " ", model,
            " use_sim:=true controllers_file:=", controllers,
            " use_camera:=", LaunchConfiguration("use_camera"),
            " camera_visual:=", LaunchConfiguration("camera_visual"),
            " real_limits:=", LaunchConfiguration("real_constraints"),
            " ", LaunchConfiguration("hw_xacro_args"),
        ]),
        value_type=str,
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([FindPackageShare("hexapod_simulation"), "launch", "gazebo.launch.py"])
        ),
        launch_arguments={"world": LaunchConfiguration("world"), "headless": LaunchConfiguration("headless")}.items(),
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": description, "use_sim_time": True}],
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        parameters=[
            {
                "config_file": PathJoinSubstitution(
                    [FindPackageShare("hexapod_simulation"), "config", "bridge.yaml"]
                ),
                "use_sim_time": True,
            }
        ],
        output="screen",
    )

    # Gazebo's point cloud uses x-forward axes; see points_frame_relabel.py.
    points_relabel = Node(
        package="hexapod_simulation",
        executable="points_frame_relabel.py",
        parameters=[{"use_sim_time": True}],
        output="screen",
        condition=IfCondition(LaunchConfiguration("use_camera")),
    )

    # Persistent world-fixed voxel map of everything the depth camera has seen.
    voxel_map = Node(
        package="hexapod_perception",
        executable="voxel_map_node",
        parameters=[{"use_sim_time": True}],
        output="screen",
        emulate_tty=True,
        condition=IfCondition(LaunchConfiguration("use_camera")),
    )

    spawn = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-name", "hexapod",
            "-topic", "robot_description",
            # Spawned at the URDF zero pose, where the feet are 159.8 mm below
            # base_link (hexapod_description README) -> ~10 mm drop.
            "-x", LaunchConfiguration("spawn_x"), "-y", LaunchConfiguration("spawn_y"), "-z", "0.17",
        ],
        output="screen",
    )

    controllers = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "hexapod_controller",
            "--controller-manager", "/controller_manager",
            "--controller-manager-timeout", "30",
            "--service-call-timeout", "10",
            "--switch-timeout", "10",
            "--activate-as-group",
        ],
        output="screen",
    )
    delayed_controllers = RegisterEventHandler(
        OnProcessExit(target_action=spawn, on_exit=[controllers])
    )

    # IMU attitude estimate (/state/attitude, complementary filter) for posture control (E4)
    state_estimator = Node(
        package="hexapod_state_estimation",
        executable="state_estimator_node",
        parameters=[{"use_sim_time": True}],
        output="screen",
        emulate_tty=True,
    )

    # Foot contact sensors -> /foot_contacts (FootContacts): stand-in for the limit-switch driver,
    # read by state_estimator_node for contact_ratio / slip_index
    contacts = Node(
        package="hexapod_simulation",
        executable="contacts_aggregator.py",
        parameters=[{"use_sim_time": True}],
        output="screen",
    )
    terrain_estimator = Node(
        package="hexapod_perception",
        executable="terrain_estimator_node",
        parameters=[{"use_sim_time": True, "depth_noise": True}],
        output="screen",
        emulate_tty=True,
        condition=IfCondition(LaunchConfiguration("ai_pipeline")),
    )
    gait_selector = Node(
        package="hexapod_gait_selector",
        executable="gait_selector_node",
        parameters=[{"use_sim_time": True, "model_path": LaunchConfiguration("model_path")}],
        output="screen",
        emulate_tty=True,
        condition=IfCondition(LaunchConfiguration("ai_pipeline")),
    )

    loco_params = [
        PathJoinSubstitution([FindPackageShare("hexapod_locomotion"), "config", LaunchConfiguration("gait_config")]),
        {
            "use_sim_time": True,
            "initial_gait": LaunchConfiguration("initial_gait"),
            "swing_profile": LaunchConfiguration("swing_profile"),
            # read back by e2_runner: the set this simulation really runs with
            "hw_set": ParameterValue(LaunchConfiguration("hw_label"), value_type=str),
            "hw_params_json": ParameterValue(LaunchConfiguration("hw_json"), value_type=str),
        },
    ]
    # Real robot's reach limits (= real.launch.py REAL_MIN_STANCE_HEIGHT_M / REAL_MAX_STEP_HEIGHT_M)
    # and the servo model of HexapodSystem (slew = max_velocity, one 20 ms cycle of delay), from hw_set.
    real_loco_params = loco_params + [{
        "min_stance_height_m": ParameterValue(LaunchConfiguration("hw_min_stance"), value_type=float),
        "max_step_height_m": ParameterValue(LaunchConfiguration("hw_max_step"), value_type=float),
        "servo_model_slew_rad_s": ParameterValue(LaunchConfiguration("hw_slew"), value_type=float),
        "servo_model_delay_ticks": ParameterValue(LaunchConfiguration("hw_delay"), value_type=int),
    }]
    locomotion_real = Node(
        package="hexapod_locomotion",
        executable="locomotion_node",
        parameters=real_loco_params,
        output="screen",
        emulate_tty=True,
        condition=IfCondition(LaunchConfiguration("real_constraints")),
    )
    locomotion = Node(
        package="hexapod_locomotion",
        executable="locomotion_node",
        parameters=loco_params,
        condition=UnlessCondition(LaunchConfiguration("real_constraints")),
        output="screen",
        # Without this, Python's stdout is block-buffered when it isn't a
        # real TTY (true for every process ros2 launch starts) -- so a
        # long-running Python node's get_logger() output (including error
        # tracebacks) just sits in an internal buffer and is never flushed
        # to the log/terminal until the process exits. C++ nodes (gazebo,
        # robot_state_publisher) don't have this problem, which is why they
        # showed up fine while locomotion_node showed nothing at all, alive
        # or not. emulate_tty makes launch allocate a pty for this process
        # so Python's own isatty() check switches it to line-buffering.
        emulate_tty=True,
    )

    # Same view as `hexapod_description display.launch.py`, but pointed at
    # the live simulation's /robot_description and TF instead of running its
    # own robot_state_publisher -- so both Gazebo and RViz reflect the same
    # spawned hexapod. Disable with `use_rviz:=false`.
    rviz = Node(
        package="rviz2",
        executable="rviz2",
        arguments=[
            "-d",
            PathJoinSubstitution([FindPackageShare("hexapod_description"), "rviz", "hexapod_sim.rviz"]),
        ],
        parameters=[{"use_sim_time": True}],
        condition=IfCondition(LaunchConfiguration("use_rviz")),
        output="screen",
    )

    return LaunchDescription(
        [
            world_arg,
            gait_arg,
            swing_arg,
            camera_arg,
            camera_visual_arg,
            x_arg,
            y_arg,
            real_arg,
            gait_config_arg,
            hw_set_arg,
            hw_overrides_arg,
            headless_arg,
            ai_arg,
            model_arg,
            rviz_arg,
            OpaqueFunction(function=check_gait_config),
            SetEnvironmentVariable("HEXAPOD_GAIT_CONFIG", LaunchConfiguration("gait_config")),   # gait_selector
            OpaqueFunction(function=apply_hw_set),
            gazebo,
            robot_state_publisher,
            bridge,
            points_relabel,
            voxel_map,
            spawn,
            delayed_controllers,
            state_estimator,
            contacts,
            terrain_estimator,
            gait_selector,
            locomotion,
            locomotion_real,
            rviz,
        ]
    )
