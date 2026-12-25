import math

from hexapod_state_estimation.attitude import ComplementaryFilter

G = 9.80665


def _accel(roll: float, pitch: float):
    # specific force of gravity in the body frame (R^T (0, 0, g)) for R = Rz Ry(pitch) Rx(roll)
    return (-G * math.sin(pitch), G * math.sin(roll) * math.cos(pitch), G * math.cos(roll) * math.cos(pitch))


def test_static_tilt_is_recovered_with_sign_conventions() -> None:
    f = ComplementaryFilter()
    for k in range(300):
        roll, pitch = f.update(k * 0.01, (0.0, 0.0, 0.0), _accel(math.radians(10), math.radians(-15)))
    assert abs(math.degrees(roll) - 10) < 1e-6
    assert abs(math.degrees(pitch) + 15) < 1e-6   # nose up = negative pitch (REP-103)


def test_gyro_carries_fast_motion_and_accel_noise_is_filtered() -> None:
    f = ComplementaryFilter(tau_s=0.5)
    f.update(0.0, (0, 0, 0), _accel(0, 0))
    rate = math.radians(20)  # 20 deg/s roll for 0.5 s
    for k in range(1, 51):
        t = k * 0.01
        f.update(t, (rate, 0, 0), _accel(rate * t, 0))
    assert abs(math.degrees(f.roll) - 10) < 0.3
    # a 1 m/s^2 forward acceleration spike for 0.1 s (5.8 deg on the accelerometer alone)
    # moves the estimate by only ~1 deg
    for k in range(51, 61):
        ax, ay, az = _accel(rate * 0.5, 0)
        f.update(k * 0.01, (0, 0, 0), (ax + 1.0, ay, az))
    assert abs(math.degrees(f.pitch)) < 1.5


def test_tilted_mount_is_removed_by_rotating_into_body() -> None:
    from hexapod_state_estimation.attitude import mount_rotation, rotate_to_body
    g = 9.81
    # Body level, board mounted at roll -4.5 deg / pitch -5.0 deg: the board sees "up" as R^T (0, 0, g).
    r = mount_rotation(math.radians(-4.5), math.radians(-5.0), 0.0)
    accel_imu = tuple(r[0][i] * 0 + r[1][i] * 0 + r[2][i] * g for i in range(3))
    roll_raw, pitch_raw = ComplementaryFilter.gravity_angles(*accel_imu)
    assert math.isclose(math.degrees(roll_raw), -4.5, abs_tol=0.05)
    assert math.isclose(math.degrees(pitch_raw), -5.0, abs_tol=0.05)
    roll, pitch = ComplementaryFilter.gravity_angles(*rotate_to_body(r, accel_imu))
    assert abs(roll) < 1e-9 and abs(pitch) < 1e-9
    # A 90 deg yaw mount maps IMU +x onto body +y.
    v = rotate_to_body(mount_rotation(0.0, 0.0, math.pi / 2), (1.0, 0.0, 0.0))
    assert math.isclose(v[0], 0.0, abs_tol=1e-12) and math.isclose(v[1], 1.0)


def test_body_orientation_removes_mount_and_zeroes_heading() -> None:
    from hexapod_state_estimation.attitude import body_orientation, quat_from_rpy, quat_mul, quat_yaw
    mount = quat_from_rpy(math.radians(-4.5), math.radians(-5.0), 0.0)
    # Body level, heading -40 deg in the filter's arbitrary world: the filter reports body * mount.
    body_true = quat_from_rpy(0.0, 0.0, math.radians(-40.0))
    q_imu = quat_mul(body_true, mount)
    yaw0 = quat_yaw(body_orientation(q_imu, mount))
    assert math.isclose(math.degrees(yaw0), -40.0, abs_tol=1e-6)
    q = body_orientation(q_imu, mount, yaw0)
    assert all(math.isclose(a, b, abs_tol=1e-9) for a, b in zip(q, (0.0, 0.0, 0.0, 1.0)))
    # Then the body pitches nose-down 10 deg and turns left 30 deg: both show up, relative to start.
    body_later = quat_mul(quat_from_rpy(0.0, 0.0, math.radians(-40.0 + 30.0)), quat_from_rpy(0.0, math.radians(10.0), 0.0))
    q = body_orientation(quat_mul(body_later, mount), mount, yaw0)
    expected = quat_mul(quat_from_rpy(0.0, 0.0, math.radians(30.0)), quat_from_rpy(0.0, math.radians(10.0), 0.0))
    assert all(math.isclose(a, b, abs_tol=1e-9) for a, b in zip(q, expected))


def test_heading_is_the_gyro_integral_about_the_vertical() -> None:
    from hexapod_state_estimation.attitude import ComplementaryFilter

    pitch, rate = math.radians(20.0), 0.3   # turning about the vertical on a 20 deg slope
    f, g = ComplementaryFilter(), 9.81
    for i in range(101):
        f.update(i * 0.01, (-rate * math.sin(pitch), 0.0, rate * math.cos(pitch)),
                 (-g * math.sin(pitch), 0.0, g * math.cos(pitch)))
    assert math.isclose(f.yaw, rate, rel_tol=0.01)
