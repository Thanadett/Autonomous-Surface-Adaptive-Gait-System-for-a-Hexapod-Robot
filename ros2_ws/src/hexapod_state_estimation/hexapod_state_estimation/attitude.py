"""Body roll/pitch from the IMU: a complementary filter (pure Python, testable).

Why a filter at all: the real IMU is a BNO055, which also outputs its own fused
orientation - but the controller must not depend on the simulator's ground-truth
orientation, so in simulation roll/pitch are estimated from the same raw signals the
BNO055 fuses (gyro + accelerometer, datasheet noise, hexapod_description).

    angle_k = alpha * (angle_{k-1} + gyro * dt) + (1 - alpha) * angle_from_gravity
    alpha   = tau / (tau + dt)        tau = 0.5 s by default

Gravity direction (REP-103, IMU at rest measures +g along its z): roll = atan2(ay, az),
pitch = atan2(-ax, sqrt(ay^2 + az^2)). Positive roll = left side up, positive pitch =
nose down. Walking accelerations at <= 0.1 m/s are < 0.5 m/s^2 and are what tau
filters out; the gyro carries the fast part. The small-angle Euler-rate approximation
(roll_rate = gx, pitch_rate = gy) is adequate below ~30 deg of tilt.
"""
from __future__ import annotations

from dataclasses import dataclass
import math


def mount_rotation(roll: float, pitch: float, yaw: float) -> tuple[tuple[float, float, float], ...]:
    """R_body_imu for an IMU mounted at fixed-axis roll/pitch/yaw in body_link (URDF <origin rpy>).

    A vector measured in the IMU frame becomes v_body = R @ v_imu (rotate_to_body).
    """
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return (
        (cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr),
        (sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr),
        (-sp, cp * sr, cp * cr),
    )


def rotate_to_body(r, v) -> tuple[float, float, float]:
    return tuple(r[i][0] * v[0] + r[i][1] * v[1] + r[i][2] * v[2] for i in range(3))


def quat_from_rpy(roll: float, pitch: float, yaw: float) -> tuple[float, float, float, float]:
    """(x, y, z, w) for fixed-axis roll/pitch/yaw (same convention as mount_rotation / URDF rpy)."""
    cr, sr = math.cos(roll / 2), math.sin(roll / 2)
    cp, sp = math.cos(pitch / 2), math.sin(pitch / 2)
    cy, sy = math.cos(yaw / 2), math.sin(yaw / 2)
    return (sr * cp * cy - cr * sp * sy, cr * sp * cy + sr * cp * sy,
            cr * cp * sy - sr * sp * cy, cr * cp * cy + sr * sp * sy)


def quat_mul(a, b) -> tuple[float, float, float, float]:
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw,
            aw * bw - ax * bx - ay * by - az * bz)


def quat_conj(q) -> tuple[float, float, float, float]:
    return (-q[0], -q[1], -q[2], q[3])


def quat_yaw(q) -> float:
    x, y, z, w = q
    return math.atan2(2.0 * (w * z + x * y), 1.0 - 2.0 * (y * y + z * z))


def body_orientation(q_world_imu, q_body_imu, yaw_zero: float = 0.0) -> tuple[float, float, float, float]:
    """Body orientation from the IMU's: q_world_body = Rz(-yaw_zero) * q_world_imu * q_body_imu^-1.

    Without a magnetometer the filter's yaw has no reference (imu_filter_madgwick seeds it
    from the accelerometer's tilt direction), so yaw_zero is captured once at start-up to
    make the body's heading 0 there; roll and pitch are unchanged by it.
    """
    q = quat_mul(q_world_imu, quat_conj(q_body_imu))
    return quat_mul(quat_from_rpy(0.0, 0.0, -yaw_zero), q)


@dataclass
class ComplementaryFilter:
    tau_s: float = 0.5
    roll: float = 0.0
    pitch: float = 0.0
    yaw: float = 0.0          # gyro integral since start (rad, not wrapped); no reference: it drifts
    initialised: bool = False
    last_t: float | None = None

    @staticmethod
    def gravity_angles(ax: float, ay: float, az: float) -> tuple[float, float]:
        roll = math.atan2(ay, az)
        pitch = math.atan2(-ax, math.hypot(ay, az))
        return roll, pitch

    def update(self, t: float, gyro, accel) -> tuple[float, float]:
        """gyro (rad/s) and accel (m/s^2) in the IMU/body frame; returns (roll, pitch) rad."""
        roll_acc, pitch_acc = self.gravity_angles(*accel)
        if not self.initialised or self.last_t is None:
            self.roll, self.pitch = roll_acc, pitch_acc
            self.initialised = True
            self.last_t = t
            return self.roll, self.pitch
        dt = t - self.last_t
        self.last_t = t
        if not (0.0 < dt < 0.5):  # clock jump (sim reset / teleport): restart from gravity
            self.roll, self.pitch = roll_acc, pitch_acc
            return self.roll, self.pitch
        self.yaw += (math.sin(self.roll) * gyro[1] + math.cos(self.roll) * gyro[2]) / max(0.2, math.cos(self.pitch)) * dt
        alpha = self.tau_s / (self.tau_s + dt)
        self.roll = alpha * (self.roll + gyro[0] * dt) + (1.0 - alpha) * roll_acc
        self.pitch = alpha * (self.pitch + gyro[1] * dt) + (1.0 - alpha) * pitch_acc
        return self.roll, self.pitch
