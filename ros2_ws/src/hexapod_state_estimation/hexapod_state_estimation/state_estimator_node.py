"""Body attitude estimate for posture control and evaluation (E4).

Publishes /state/attitude (geometry_msgs/Vector3Stamped: x = roll, y = pitch, z = 0,
radians, REP-103) at the IMU rate from /imu/data using attitude.ComplementaryFilter
(gyro + accelerometer only - never the simulator's orientation field, which is ground
truth). locomotion_node's posture controller subscribes to it; hexapod_evaluation
records it next to the ground-truth tilt to report the estimation error.

mount_rpy (roll pitch yaw, rad; default 0 0 0) is how the IMU board sits in body_link, as
in the URDF imu_link <origin rpy>: gyro and accel are rotated into body_link before the
filter, so a tilted board does not read as a tilted body. On the real robot real.launch.py
passes its imu_rpy (the same value as the body_link -> imu_link static transform).

Still not implemented (the fused TerrainFeatures message, contact ratio / slip index):
publishing fabricated values would mislead hexapod_gait_selector, see the README.
"""
from __future__ import annotations

import rclpy
from geometry_msgs.msg import Vector3Stamped
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu

from .attitude import ComplementaryFilter, mount_rotation, rotate_to_body


class StateEstimatorNode(Node):
    def __init__(self) -> None:
        super().__init__("state_estimator_node")
        self.declare_parameter("attitude_tau_s", 0.5)
        self.declare_parameter("mount_rpy", [0.0, 0.0, 0.0])
        self.filter = ComplementaryFilter(tau_s=float(self.get_parameter("attitude_tau_s").value))
        mount = [float(v) for v in self.get_parameter("mount_rpy").value]
        if len(mount) != 3:
            raise ValueError(f"mount_rpy needs 3 values (roll pitch yaw), got {mount}")
        self.mount = mount_rotation(*mount) if any(mount) else None
        self.publisher = self.create_publisher(Vector3Stamped, "/state/attitude", 10)
        self.create_subscription(Imu, "/imu/data", self.on_imu, qos_profile_sensor_data)
        self.get_logger().info(
            "state_estimator_node: /imu/data -> /state/attitude (complementary filter), "
            f"IMU mount rpy {mount} rad")

    def on_imu(self, msg: Imu) -> None:
        t = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        g, a = msg.angular_velocity, msg.linear_acceleration
        gyro, accel = (g.x, g.y, g.z), (a.x, a.y, a.z)
        if self.mount is not None:
            gyro, accel = rotate_to_body(self.mount, gyro), rotate_to_body(self.mount, accel)
        roll, pitch = self.filter.update(t, gyro, accel)
        out = Vector3Stamped()
        out.header = msg.header
        out.vector.x, out.vector.y, out.vector.z = float(roll), float(pitch), 0.0
        self.publisher.publish(out)


def main() -> None:
    rclpy.init()
    node = StateEstimatorNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
