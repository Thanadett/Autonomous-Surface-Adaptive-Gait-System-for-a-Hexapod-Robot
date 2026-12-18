"""Depth camera -> terrain features, fused with the body features into /terrain_features.

AI pipeline (18 Dec 2026), stage 1 of the perception plan: plane fit first, a CNN later.

  /camera/points (PointCloud2, camera_link)  --+
  /state/attitude (roll, pitch from the IMU)  --+--> terrain_features.terrain_features()
  /state/body_features (hexapod_state_estimation) ---------------------------+
                                                                             v
                                   /terrain_features (TerrainFeatures) at rate_hz

Only the latest cloud is processed (at rate_hz, not at the camera's 30 Hz) so the
node never queues up: the features are at most one period + the fit old. The fit time is
logged every 10 s (budget on the RPi 5: well under the 100 ms period).

valid = terrain fit ok AND body features valid AND both fresh (< max_age_s).
depth_noise (sim only): add D435i-like range noise to the simulated cloud.
"""
from __future__ import annotations

import math
import time

import numpy as np
import rclpy
from geometry_msgs.msg import Vector3Stamped
from rclpy.duration import Duration
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2
from tf2_ros import Buffer, TransformException, TransformListener

from hexapod_interfaces.msg import TerrainFeatures

from .terrain_features import TerrainConfig, add_depth_noise, terrain_features

BODY_FIELDS = ("body_roll_rad", "body_pitch_rad", "body_roll_rate_rad_s", "body_pitch_rate_rad_s",
               "tilt_variance", "contact_ratio", "slip_index")


def quat_matrix(x: float, y: float, z: float, w: float) -> np.ndarray:
    return np.array((
        (1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
        (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
        (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)),
    ))


class TerrainEstimatorNode(Node):
    def __init__(self) -> None:
        super().__init__("terrain_estimator_node")
        self.declare_parameter("rate_hz", 10.0)
        self.declare_parameter("base_frame", "base_link")
        self.declare_parameter("max_age_s", 0.5)
        self.declare_parameter("depth_noise", False)
        self.declare_parameter("roi_x_min_m", TerrainConfig.x_min_m)
        self.declare_parameter("roi_x_max_m", TerrainConfig.x_max_m)
        self.declare_parameter("roi_half_width_m", TerrainConfig.half_width_m)
        self.cfg = TerrainConfig(x_min_m=float(self.get_parameter("roi_x_min_m").value),
                                 x_max_m=float(self.get_parameter("roi_x_max_m").value),
                                 half_width_m=float(self.get_parameter("roi_half_width_m").value))
        self.base_frame = str(self.get_parameter("base_frame").value)
        self.max_age = float(self.get_parameter("max_age_s").value)
        self.depth_noise = bool(self.get_parameter("depth_noise").value)
        self.rng = np.random.default_rng(0)
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        self.extrinsic: dict[str, tuple] = {}
        self.cloud: PointCloud2 | None = None
        self.attitude = (math.nan, math.nan)
        self.body: TerrainFeatures | None = None
        self.terrain = None
        self.terrain_time = None
        self.fit_ms: list[float] = []
        self.last_report = time.monotonic()

        self.create_subscription(PointCloud2, "/camera/points", self.on_cloud, qos_profile_sensor_data)
        self.create_subscription(Vector3Stamped, "/state/attitude", self.on_attitude, 10)
        self.create_subscription(TerrainFeatures, "/state/body_features", self.on_body, 10)
        self.publisher = self.create_publisher(TerrainFeatures, "/terrain_features", 10)
        self.create_timer(1.0 / float(self.get_parameter("rate_hz").value), self.tick)
        self.get_logger().info(
            f"terrain_estimator_node: plane fit over x {self.cfg.x_min_m:.2f}-{self.cfg.x_max_m:.2f} m, "
            f"|y| <= {self.cfg.half_width_m:.2f} m ahead of {self.base_frame}; depth noise {self.depth_noise}")

    def on_cloud(self, msg: PointCloud2) -> None:
        self.cloud = msg

    def on_attitude(self, msg: Vector3Stamped) -> None:
        self.attitude = (float(msg.vector.x), float(msg.vector.y))

    def on_body(self, msg: TerrainFeatures) -> None:
        self.body = msg

    def _extrinsic(self, frame: str):
        if frame not in self.extrinsic:
            try:
                tf = self.tf_buffer.lookup_transform(self.base_frame, frame, Time(), timeout=Duration(seconds=0.0))
            except TransformException:
                return None
            q, p = tf.transform.rotation, tf.transform.translation
            self.extrinsic[frame] = (quat_matrix(q.x, q.y, q.z, q.w), np.array((p.x, p.y, p.z)))
            self.get_logger().info(f"camera extrinsic {self.base_frame} <- {frame}: t = "
                                   f"{np.round(self.extrinsic[frame][1], 4).tolist()}")
        return self.extrinsic[frame]

    def process_cloud(self) -> None:
        msg, self.cloud = self.cloud, None
        if msg is None:
            return
        extrinsic = self._extrinsic(msg.header.frame_id)
        if extrinsic is None:
            return
        t0 = time.perf_counter()
        pts = point_cloud2.read_points_numpy(msg, field_names=("x", "y", "z"), skip_nans=True)
        pts = pts.astype(float)[::2]   # every 2nd point: 50k -> 25k before the ROI crop
        if self.depth_noise:
            pts = add_depth_noise(pts, self.rng)
        self.terrain = terrain_features(pts, extrinsic, *self.attitude, cfg=self.cfg, rng=self.rng)
        self.terrain_time = Time.from_msg(msg.header.stamp)
        self.fit_ms.append((time.perf_counter() - t0) * 1000.0)

    def tick(self) -> None:
        self.process_cloud()
        now = self.get_clock().now()
        out = TerrainFeatures()
        out.header.stamp = now.to_msg()
        out.header.frame_id = self.base_frame
        terrain_ok = False
        if self.terrain is not None:
            for key in ("slope_pitch_rad", "slope_roll_rad", "roughness_m", "max_step_height_m"):
                setattr(out, key, float(self.terrain[key]))
            age = (now - self.terrain_time).nanoseconds * 1e-9
            terrain_ok = bool(self.terrain["valid"]) and age <= self.max_age
        else:
            out.slope_pitch_rad = out.slope_roll_rad = out.roughness_m = out.max_step_height_m = math.nan
        body_ok = False
        if self.body is not None:
            for key in BODY_FIELDS:
                setattr(out, key, float(getattr(self.body, key)))
            age = (now - Time.from_msg(self.body.header.stamp)).nanoseconds * 1e-9
            body_ok = bool(self.body.valid) and age <= self.max_age
        else:
            for key in BODY_FIELDS:
                setattr(out, key, math.nan)
        out.valid = terrain_ok and body_ok
        self.publisher.publish(out)
        if time.monotonic() - self.last_report > 10.0 and self.fit_ms:
            self.get_logger().info(f"plane fit {np.median(self.fit_ms):.1f} ms median, {max(self.fit_ms):.1f} ms max "
                                   f"({len(self.fit_ms)} clouds); last valid={out.valid}")
            self.fit_ms, self.last_report = [], time.monotonic()


def main() -> None:
    rclpy.init()
    node = TerrainEstimatorNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
