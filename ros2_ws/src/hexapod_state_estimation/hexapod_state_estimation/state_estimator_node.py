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

publish_body_imu (default false; real.launch.py sets it) also publishes /imu/body: the
filter's orientation turned into body_link (mount_rpy removed) with the heading zeroed at
the first message, so RViz shows the IMU facing the robot's front. Madgwick runs without
a magnetometer, so its own yaw is arbitrary (seeded from the board's tilt direction).
~/zero_yaw (std_srvs/Trigger) re-zeroes the heading to the current one.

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
from std_srvs.srv import Trigger

from .attitude import (ComplementaryFilter, body_orientation, mount_rotation, quat_from_rpy,
                       quat_yaw, rotate_to_body)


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
        self.declare_parameter("publish_body_imu", False)
        self.q_body_imu = quat_from_rpy(*mount)
        self.yaw_zero = None  # captured from the first /imu/data orientation
        self.last_q_imu = None
        self.body_imu_pub = None
        if bool(self.get_parameter("publish_body_imu").value):
            self.body_imu_pub = self.create_publisher(Imu, "/imu/body", qos_profile_sensor_data)
            self.create_service(Trigger, "~/zero_yaw", self.on_zero_yaw)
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
        if self.body_imu_pub is not None:
            self.publish_body_imu(msg, gyro, accel)

    def publish_body_imu(self, msg: Imu, gyro, accel) -> None:
        o = msg.orientation
        q_imu = (o.x, o.y, o.z, o.w)
        if q_imu == (0.0, 0.0, 0.0, 0.0):
            return
        if self.yaw_zero is None:
            self.yaw_zero = quat_yaw(body_orientation(q_imu, self.q_body_imu))
            self.get_logger().info(f"/imu/body heading zeroed (filter yaw {self.yaw_zero:.3f} rad)")
        self.last_q_imu = q_imu
        q = body_orientation(q_imu, self.q_body_imu, self.yaw_zero)
        body = Imu()
        body.header.stamp = msg.header.stamp
        body.header.frame_id = "body_link"
        body.orientation.x, body.orientation.y, body.orientation.z, body.orientation.w = q
        body.orientation_covariance = msg.orientation_covariance
        body.angular_velocity.x, body.angular_velocity.y, body.angular_velocity.z = (float(v) for v in gyro)
        body.angular_velocity_covariance = msg.angular_velocity_covariance
        body.linear_acceleration.x, body.linear_acceleration.y, body.linear_acceleration.z = (float(v) for v in accel)
        body.linear_acceleration_covariance = msg.linear_acceleration_covariance
        self.body_imu_pub.publish(body)

    def on_zero_yaw(self, _request, response):
        q_imu = self.last_q_imu
        if q_imu is None:
            response.success, response.message = False, "no /imu/data orientation yet"
            return response
        self.yaw_zero = quat_yaw(body_orientation(q_imu, self.q_body_imu))
        response.success, response.message = True, f"heading zeroed (filter yaw {self.yaw_zero:.3f} rad)"
        return response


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
