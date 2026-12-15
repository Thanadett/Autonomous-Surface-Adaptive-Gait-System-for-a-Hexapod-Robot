#!/usr/bin/env python3
"""Walk the simulated hexapod forward with each swing profile in turn (15 Dec 2026).

Needs the simulation already running, e.g.

    ros2 launch hexapod_bringup sim.launch.py world:=flat_world.sdf initial_gait:=tripod

then

    /usr/bin/python3 scripts/swing_profile_demo.py [--speed 0.05] [--settle 5] [--measure 12]
                                                   [--profiles cycloid bezier ...]
                                                   [--steps 0.02 0.035] [--repeat 2]

For every profile: /swing_profile_command, `settle` s of walking (the cycle stretch of
the profile ramps in over up to ~3 s and every leg must take one new swing), then
`measure` s timed with the ground-truth odom -> base_link TF. Prints the forward speed,
sideways drift and peak roll/pitch per profile. Watch the legs in Gazebo meanwhile.
"""
from __future__ import annotations

import argparse
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from rclpy.time import Time
from std_msgs.msg import Bool, Float64, String
from tf2_ros import Buffer, TransformListener

PROFILES = ("matched_quintic", "rectangular", "trapezoidal", "sinusoidal", "cycloid", "bezier")


class Demo(Node):
    def __init__(self) -> None:
        super().__init__("swing_profile_demo", parameter_overrides=[
            rclpy.parameter.Parameter("use_sim_time", rclpy.Parameter.Type.BOOL, True)])
        self.cmd = self.create_publisher(Twist, "/cmd_vel", 10)
        self.profile = self.create_publisher(String, "/swing_profile_command", 10)
        self.step = self.create_publisher(Float64, "/step_height_command", 10)
        self.ready = False
        self.create_subscription(Bool, "/locomotion/ready", self._on_ready, 10)
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

    def _on_ready(self, message: Bool) -> None:
        self.ready = self.ready or bool(message.data)

    def spin_for(self, seconds: float, speed: float, samples: list | None = None) -> None:
        """Keep publishing the walk command for `seconds` of sim time."""
        end = None
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            now = self.get_clock().now().nanoseconds * 1e-9
            if now == 0.0:
                continue
            end = end if end is not None else now + seconds
            if now >= end:
                return
            message = Twist()
            message.linear.x = speed
            self.cmd.publish(message)
            if samples is not None:
                pose = self.pose()
                if pose is not None:
                    samples.append(pose)

    def pose(self):
        try:
            tf = self.tf_buffer.lookup_transform("odom", "base_link", Time())
        except Exception:  # noqa: BLE001 - not available yet
            return None
        t, q = tf.transform.translation, tf.transform.rotation
        roll = math.atan2(2 * (q.w * q.x + q.y * q.z), 1 - 2 * (q.x * q.x + q.y * q.y))
        pitch = math.asin(max(-1.0, min(1.0, 2 * (q.w * q.y - q.z * q.x))))
        yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))
        stamp = tf.header.stamp.sec + tf.header.stamp.nanosec * 1e-9
        return stamp, t.x, t.y, roll, pitch, yaw


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--speed", type=float, default=0.05, help="forward command, m/s")
    parser.add_argument("--settle", type=float, default=5.0, help="s of walking before measuring")
    parser.add_argument("--measure", type=float, default=12.0, help="s measured per profile")
    parser.add_argument("--profiles", nargs="+", default=list(PROFILES), choices=PROFILES)
    parser.add_argument("--steps", nargs="+", type=float, default=[0.020],
                        help="step heights (m) on /step_height_command, each with every profile")
    parser.add_argument("--repeat", type=int, default=1, help="runs per (step, profile)")
    args = parser.parse_args()

    rclpy.init()
    node = Demo()
    print("waiting for /locomotion/ready ...", flush=True)
    while rclpy.ok() and not node.ready:
        rclpy.spin_once(node, timeout_sec=0.1)
    node.spin_for(3.0, 0.0)  # stand-up

    rows = []
    runs = [(step, name, k) for step in args.steps for k in range(args.repeat) for name in args.profiles]
    for step, name, k in runs:
        node.step.publish(Float64(data=step))
        node.profile.publish(String(data=name))
        print(f"-> step {step * 1000:.0f} mm, {name} (run {k + 1}): settling {args.settle:.0f} s, "
              f"measuring {args.measure:.0f} s", flush=True)
        node.spin_for(args.settle, args.speed)
        samples: list = []
        node.spin_for(args.measure, args.speed, samples)
        samples = [s for s in samples if s is not None]
        if len(samples) < 2 or samples[-1][0] <= samples[0][0]:
            rows.append((step, name, None))
            continue
        t0, x0, y0, _, _, yaw0 = samples[0]
        t1, x1, y1, *_ = samples[-1]
        dx, dy = x1 - x0, y1 - y0
        forward = (dx * math.cos(yaw0) + dy * math.sin(yaw0)) / (t1 - t0)
        side = (-dx * math.sin(yaw0) + dy * math.cos(yaw0)) / (t1 - t0)
        tilt = max(max(abs(s[3]), abs(s[4])) for s in samples)
        rows.append((step, name, (forward, side, tilt)))
    node.spin_for(1.0, 0.0)
    node.step.publish(Float64(data=0.020))
    node.profile.publish(String(data="matched_quintic"))
    node.spin_for(0.5, 0.0)

    print(f"\ncommand {args.speed * 1000:.0f} mm/s forward")
    print(f"{'step':>5s} {'profile':16s} {'forward mm/s':>12s} {'% of cmd':>8s} {'drift mm/s':>10s} {'max tilt deg':>12s}")
    for step, name, result in rows:
        if result is None:
            print(f"{step * 1000:5.0f} {name:16s} {'no odom TF':>12s}")
            continue
        forward, side, tilt = result
        print(f"{step * 1000:5.0f} {name:16s} {forward * 1000:12.1f} {100 * forward / args.speed:8.0f} "
              f"{side * 1000:10.1f} {math.degrees(tilt):12.2f}")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
