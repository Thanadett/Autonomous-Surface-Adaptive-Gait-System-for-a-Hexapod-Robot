"""Gamepad (Xbox) teleop for the hexapod: /joy -> /cmd_vel, /stance_height_command,
/gesture_command and /set_gait_mode.

Safety: nothing moves unless the deadman button (LB) is held. Releasing it
sends a zero Twist straight away, and locomotion_node's own command timeout
stops the robot if this node or the gamepad link dies.

Default layout (joy_node's SDL game-controller mapping on ROS 2 Jazzy; check
yours with `ros2 topic echo /joy` and override the *_axis / *_button params):

  hold LB              deadman: enables everything below
  left stick           forward/back + strafe
  right stick (x)      turn
  D-pad left / right   speed -/+ 10 %  (starts at speed_fraction)
  D-pad up / down      stance height +/- stance_height_step_m
  RB                   next gait: tripod -> ripple -> wave (MANUAL:<gait>)
  A / B / X            gesture bow / wave / sway

Run: `ros2 run joy joy_node` + `ros2 run hexapod_locomotion teleop_joy`
(real.launch.py starts both).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import Joy
from std_msgs.msg import Float64, String

from hexapod_interfaces.srv import SetGaitMode

GAITS = ("tripod", "ripple", "wave")


@dataclass
class JoyLayout:
    axis_linear_x: int = 1
    axis_linear_y: int = 0
    axis_angular_z: int = 2
    scale_linear_x: float = 1.0     # flip to -1 if pushing the stick up drives backwards
    scale_linear_y: float = 1.0
    scale_angular_z: float = 1.0
    deadman_button: int = 9         # LB
    gait_button: int = 10           # RB
    height_up_button: int = 11      # D-pad up
    height_down_button: int = 12    # D-pad down
    speed_down_button: int = 13     # D-pad left
    speed_up_button: int = 14       # D-pad right
    gesture_buttons: dict[int, str] = field(default_factory=lambda: {0: "bow", 1: "wave", 2: "sway"})
    deadzone: float = 0.1


@dataclass
class JoyActions:
    """What one /joy message asks for (pure data, so the mapping is unit-testable)."""
    twist: tuple[float, float, float] = (0.0, 0.0, 0.0)  # fractions of the limits, -1..1
    speed_delta: float = 0.0
    height_delta: int = 0
    next_gait: bool = False
    gesture: str | None = None


def _axis(axes, index: int, deadzone: float) -> float:
    if index < 0 or index >= len(axes):
        return 0.0
    value = float(axes[index])
    if abs(value) < deadzone:
        return 0.0
    # rescale so the output starts from 0 at the deadzone edge
    sign = 1.0 if value > 0 else -1.0
    return sign * min(1.0, (abs(value) - deadzone) / (1.0 - deadzone))


class JoyMapper:
    """Turns raw axes/buttons into JoyActions; buttons act on the press edge only."""

    def __init__(self, layout: JoyLayout) -> None:
        self.layout = layout
        self.previous: list[int] = []

    def _pressed(self, buttons, index: int) -> bool:
        if index < 0 or index >= len(buttons):
            return False
        before = self.previous[index] if index < len(self.previous) else 0
        return bool(buttons[index]) and not before

    def update(self, axes, buttons) -> JoyActions:
        lay = self.layout
        actions = JoyActions()
        held = 0 <= lay.deadman_button < len(buttons) and bool(buttons[lay.deadman_button])
        if held:
            actions.twist = (
                lay.scale_linear_x * _axis(axes, lay.axis_linear_x, lay.deadzone),
                lay.scale_linear_y * _axis(axes, lay.axis_linear_y, lay.deadzone),
                lay.scale_angular_z * _axis(axes, lay.axis_angular_z, lay.deadzone),
            )
            if self._pressed(buttons, lay.speed_up_button):
                actions.speed_delta += 0.1
            if self._pressed(buttons, lay.speed_down_button):
                actions.speed_delta -= 0.1
            if self._pressed(buttons, lay.height_up_button):
                actions.height_delta += 1
            if self._pressed(buttons, lay.height_down_button):
                actions.height_delta -= 1
            actions.next_gait = self._pressed(buttons, lay.gait_button)
            for index, name in lay.gesture_buttons.items():
                if self._pressed(buttons, index):
                    actions.gesture = name
        self.previous = [int(b) for b in buttons]
        return actions


class TeleopJoy(Node):
    def __init__(self) -> None:
        super().__init__("teleop_joy")
        defaults = JoyLayout()
        for name in ("axis_linear_x", "axis_linear_y", "axis_angular_z", "deadman_button", "gait_button",
                     "height_up_button", "height_down_button", "speed_down_button", "speed_up_button"):
            self.declare_parameter(name, getattr(defaults, name))
        for name in ("scale_linear_x", "scale_linear_y", "scale_angular_z", "deadzone"):
            self.declare_parameter(name, getattr(defaults, name))
        self.declare_parameter("gesture_buttons", [0, 1, 2])  # bow, wave, sway
        self.declare_parameter("max_linear_x_m_s", 0.10)
        self.declare_parameter("max_linear_y_m_s", 0.10)
        self.declare_parameter("max_angular_z_rad_s", 0.40)
        self.declare_parameter("speed_fraction", 0.3)
        self.declare_parameter("stance_height_m", 0.100)
        self.declare_parameter("stance_height_step_m", 0.005)
        self.declare_parameter("min_stance_height_m", 0.060)
        self.declare_parameter("max_stance_height_m", 0.135)
        self.declare_parameter("initial_gait", "tripod")
        self.declare_parameter("rate_hz", 20.0)

        p = lambda n: self.get_parameter(n).value  # noqa: E731
        layout = JoyLayout(**{n: p(n) for n in (
            "axis_linear_x", "axis_linear_y", "axis_angular_z", "deadman_button", "gait_button",
            "height_up_button", "height_down_button", "speed_down_button", "speed_up_button",
            "scale_linear_x", "scale_linear_y", "scale_angular_z", "deadzone")})
        layout.gesture_buttons = dict(zip(p("gesture_buttons"), ("bow", "wave", "sway")))
        self.mapper = JoyMapper(layout)
        self.limits = (float(p("max_linear_x_m_s")), float(p("max_linear_y_m_s")), float(p("max_angular_z_rad_s")))
        self.speed = min(1.0, max(0.1, float(p("speed_fraction"))))
        self.height = float(p("stance_height_m"))
        self.height_step = float(p("stance_height_step_m"))
        self.height_range = (float(p("min_stance_height_m")), float(p("max_stance_height_m")))
        initial = str(p("initial_gait"))
        self.gait_index = GAITS.index(initial) if initial in GAITS else 0
        self.twist = (0.0, 0.0, 0.0)

        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.height_pub = self.create_publisher(Float64, "/stance_height_command", 10)
        self.gesture_pub = self.create_publisher(String, "/gesture_command", 10)
        self.gait_client = self.create_client(SetGaitMode, "/set_gait_mode")
        self.create_subscription(Joy, "/joy", self.on_joy, 10)
        self.create_timer(1.0 / float(p("rate_hz")), self.publish_twist)
        self.get_logger().info(f"teleop_joy ready: hold LB to move, speed {self.speed:.0%}, gait {GAITS[self.gait_index]}")

    def on_joy(self, message: Joy) -> None:
        actions = self.mapper.update(message.axes, message.buttons)
        moving_before = any(self.twist)
        self.twist = actions.twist
        if moving_before and not any(self.twist):
            self.publish_twist()  # stop at once on deadman release, don't wait for the timer
        if actions.speed_delta:
            self.speed = min(1.0, max(0.1, self.speed + actions.speed_delta))
            self.get_logger().info(f"speed {self.speed:.0%}")
        if actions.height_delta:
            low, high = self.height_range
            self.height = min(high, max(low, self.height + actions.height_delta * self.height_step))
            self.height_pub.publish(Float64(data=self.height))
            self.get_logger().info(f"stance height {self.height * 100:.1f} cm")
        if actions.next_gait:
            self.gait_index = (self.gait_index + 1) % len(GAITS)
            self.request_gait(GAITS[self.gait_index])
        if actions.gesture:
            self.gesture_pub.publish(String(data=actions.gesture))

    def request_gait(self, gait: str) -> None:
        if not self.gait_client.service_is_ready():
            self.get_logger().warning("/set_gait_mode is not available (is locomotion_node running?)")
            return
        future = self.gait_client.call_async(SetGaitMode.Request(mode=f"MANUAL:{gait}"))
        future.add_done_callback(
            lambda f: self.get_logger().info(f"gait -> {gait}: {f.result().message if f.result() else 'no reply'}"))

    def publish_twist(self) -> None:
        message = Twist()
        message.linear.x = self.twist[0] * self.speed * self.limits[0]
        message.linear.y = self.twist[1] * self.speed * self.limits[1]
        message.angular.z = self.twist[2] * self.speed * self.limits[2]
        self.cmd_pub.publish(message)


def main() -> None:
    rclpy.init()
    node = TeleopJoy()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.twist = (0.0, 0.0, 0.0)
        node.publish_twist()
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
