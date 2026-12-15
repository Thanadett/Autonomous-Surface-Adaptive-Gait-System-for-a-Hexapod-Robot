"""Keyboard teleop for the hexapod: publishes /cmd_vel, /stance_height_command
and /gesture_command, and calls /set_gait_mode.

A terminal can't report key releases, so movement keys *latch*: the last
direction keeps being republished at `rate_hz` (well inside locomotion_node's
command_timeout_s deadman) until you press space or another direction.
Run it in its own terminal: `ros2 run hexapod_locomotion teleop_keyboard`.
"""
from __future__ import annotations

import select
import sys
import termios
import tty

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_msgs.msg import Float64, String

from hexapod_interfaces.srv import SetGaitMode

from .trajectory import SWING_PROFILES

HELP = """
Hexapod keyboard teleop
-----------------------
  w / s : forward / backward        (latched until space)
  a / d : strafe left / right
  q / e : turn left / right
  space : stop
  + / - : speed up / down (10%..100% of the limits)
  r / f : stance height up / down
  1 / 2 / 3 : gesture bow / wave / sway
  g     : next gait: tripod -> ripple -> wave (MANUAL:<gait>)
  t     : gait mode AUTO (gait_selector chooses)
  p     : next swing profile: matched_quintic -> rectangular -> trapezoidal -> sinusoidal -> cycloid -> bezier
  x or Ctrl-C : quit
"""

# key -> (linear x, linear y, angular z) as fractions of the speed limits
MOVES = {
    "w": (1.0, 0.0, 0.0),
    "s": (-1.0, 0.0, 0.0),
    "a": (0.0, 1.0, 0.0),
    "d": (0.0, -1.0, 0.0),
    "q": (0.0, 0.0, 1.0),
    "e": (0.0, 0.0, -1.0),
    " ": (0.0, 0.0, 0.0),
}
GESTURES = {"1": "bow", "2": "wave", "3": "sway"}
GAITS = ("tripod", "ripple", "wave")


class TeleopKeyboard(Node):
    def __init__(self) -> None:
        super().__init__("teleop_keyboard")
        self.declare_parameter("max_linear_x_m_s", 0.10)
        self.declare_parameter("max_linear_y_m_s", 0.10)
        self.declare_parameter("max_angular_z_rad_s", 0.40)
        self.declare_parameter("stance_height_m", 0.100)
        self.declare_parameter("stance_height_step_m", 0.005)
        self.declare_parameter("min_stance_height_m", 0.060)
        self.declare_parameter("max_stance_height_m", 0.135)
        self.declare_parameter("rate_hz", 20.0)
        # starting speed as a fraction of the limits (real.launch.py: 0.3 for the first tests)
        self.declare_parameter("speed_fraction", 0.5)
        # where the "g" cycle starts; match locomotion_node's initial_gait
        self.declare_parameter("initial_gait", "tripod")

        self.max_x = float(self.get_parameter("max_linear_x_m_s").value)
        self.max_y = float(self.get_parameter("max_linear_y_m_s").value)
        self.max_z = float(self.get_parameter("max_angular_z_rad_s").value)
        self.height = float(self.get_parameter("stance_height_m").value)
        self.height_step = float(self.get_parameter("stance_height_step_m").value)
        self.min_height = float(self.get_parameter("min_stance_height_m").value)
        self.max_height = float(self.get_parameter("max_stance_height_m").value)

        self.direction = (0.0, 0.0, 0.0)
        self.speed = min(1.0, max(0.1, float(self.get_parameter("speed_fraction").value)))
        initial = str(self.get_parameter("initial_gait").value)
        self.gait_index = GAITS.index(initial) if initial in GAITS else 0

        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.height_pub = self.create_publisher(Float64, "/stance_height_command", 10)
        self.gesture_pub = self.create_publisher(String, "/gesture_command", 10)
        self.swing_pub = self.create_publisher(String, "/swing_profile_command", 10)
        self.swing_index = 0  # SWING_PROFILES[0] = matched_quintic, locomotion_node's default
        self.gait_client = self.create_client(SetGaitMode, "/set_gait_mode")
        self.create_timer(1.0 / float(self.get_parameter("rate_hz").value), self.publish_command)

    def publish_command(self) -> None:
        message = Twist()
        message.linear.x = self.direction[0] * self.speed * self.max_x
        message.linear.y = self.direction[1] * self.speed * self.max_y
        message.angular.z = self.direction[2] * self.speed * self.max_z
        self.cmd_pub.publish(message)

    def handle_key(self, key: str) -> bool:
        """Apply one keypress; returns False when the user asked to quit."""
        if key in ("x", "\x03"):
            return False
        if key in MOVES:
            self.direction = MOVES[key]
        elif key in ("+", "="):
            self.speed = min(1.0, self.speed + 0.1)
            print(f"\rspeed {self.speed:.0%}    ", end="", flush=True)
        elif key in ("-", "_"):
            self.speed = max(0.1, self.speed - 0.1)
            print(f"\rspeed {self.speed:.0%}    ", end="", flush=True)
        elif key in ("r", "f"):
            delta = self.height_step if key == "r" else -self.height_step
            self.height = min(self.max_height, max(self.min_height, self.height + delta))
            self.height_pub.publish(Float64(data=self.height))
            print(f"\rstance height {self.height * 100:.1f} cm    ", end="", flush=True)
        elif key in GESTURES:
            self.direction = MOVES[" "]
            self.gesture_pub.publish(String(data=GESTURES[key]))
        elif key == "g":
            self.gait_index = (self.gait_index + 1) % len(GAITS)
            self.request_gait_mode(f"MANUAL:{GAITS[self.gait_index]}")
        elif key == "t":
            self.request_gait_mode("AUTO")
        elif key == "p":
            self.swing_index = (self.swing_index + 1) % len(SWING_PROFILES)
            self.swing_pub.publish(String(data=SWING_PROFILES[self.swing_index]))
            print(f"\rswing profile {SWING_PROFILES[self.swing_index]}    ", end="", flush=True)
        return True

    def request_gait_mode(self, mode: str) -> None:
        """Async call so the key loop never blocks; the reply arrives via spin_once."""
        if not self.gait_client.service_is_ready():
            print("\r/set_gait_mode is not available (is locomotion_node running?)    ", end="", flush=True)
            return
        future = self.gait_client.call_async(SetGaitMode.Request(mode=mode))
        future.add_done_callback(lambda f: print(
            f"\rgait mode {mode}: {f.result().message if f.result() else 'no reply'}    ", end="", flush=True))

    def stop(self) -> None:
        self.direction = MOVES[" "]
        self.publish_command()


def main() -> None:
    if not sys.stdin.isatty():
        sys.exit("teleop_keyboard needs an interactive terminal (stdin is not a TTY)")

    rclpy.init()
    node = TeleopKeyboard()
    settings = termios.tcgetattr(sys.stdin)
    print(HELP)
    try:
        tty.setcbreak(sys.stdin.fileno())
        running = True
        while running and rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.05)
            if select.select([sys.stdin], [], [], 0)[0]:
                running = node.handle_key(sys.stdin.read(1).lower())
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.stop()
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
