"""Body attitude estimate for posture control and evaluation (E4).

Publishes /state/attitude (geometry_msgs/Vector3Stamped: x = roll, y = pitch, z = heading,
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

Body features (AI pipeline, 18 Dec 2026): /state/body_features (TerrainFeatures with only
the body-state fields filled, terrain fields NaN) at body_features_rate_hz from the
attitude estimate, the gyro, /foot_contacts (FootContacts) and the gait plan
(/locomotion_state) - see body_features.py. hexapod_perception's terrain_estimator_node
merges it with the depth-camera half into /terrain_features.
"""
from __future__ import annotations

import math

import rclpy
from geometry_msgs.msg import Vector3Stamped
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu
from std_srvs.srv import Trigger

from hexapod_interfaces.msg import FootContacts, LocomotionState, TerrainFeatures

from .attitude import (ComplementaryFilter, body_orientation, mount_rotation, quat_from_rpy,
                       quat_yaw, rotate_to_body)
from .body_features import BodyFeatureTracker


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
        # body half of TerrainFeatures (AI pipeline)
        self.declare_parameter("body_features_rate_hz", 10.0)
        self.declare_parameter("body_features_window_s", 1.0)
        self.body = BodyFeatureTracker(window_s=float(self.get_parameter("body_features_window_s").value))
        self.body_pub = self.create_publisher(TerrainFeatures, "/state/body_features", 10)
        self.create_subscription(FootContacts, "/foot_contacts", self.on_contacts, 10)
        self.create_subscription(LocomotionState, "/locomotion_state", self.on_loco, 10)
        self.create_timer(1.0 / float(self.get_parameter("body_features_rate_hz").value), self.publish_body)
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
        self.body.add_attitude(t, float(roll), float(pitch), float(gyro[0]), float(gyro[1]))
        out = Vector3Stamped()
        out.header = msg.header
        out.vector.x, out.vector.y, out.vector.z = float(roll), float(pitch), float(self.filter.yaw)
        self.publisher.publish(out)
        if self.body_imu_pub is not None:
            self.publish_body_imu(msg, gyro, accel)

    def _now_s(self) -> float:
        return self.get_clock().now().nanoseconds * 1e-9

    def on_contacts(self, msg: FootContacts) -> None:
        self.body.add_contacts(self._now_s(), msg.contact)

    def on_loco(self, msg: LocomotionState) -> None:
        self.body.add_swing(msg.leg_in_swing)

    def publish_body(self) -> None:
        f = self.body.features(self._now_s())
        out = TerrainFeatures()
        out.header.stamp = self.get_clock().now().to_msg()
        out.header.frame_id = "base_link"
        out.slope_pitch_rad = out.slope_roll_rad = out.roughness_m = out.max_step_height_m = math.nan
        for key in ("body_roll_rad", "body_pitch_rad", "body_roll_rate_rad_s", "body_pitch_rate_rad_s",
                    "tilt_variance", "contact_ratio", "slip_index"):
            setattr(out, key, float(f[key]))
        out.valid = bool(f["valid"])
        self.body_pub.publish(out)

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
