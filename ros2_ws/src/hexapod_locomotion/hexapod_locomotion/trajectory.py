"""Foot paths: constant-velocity stance and a velocity-matched quintic swing.

Ported from 49x_Hexapod_test. 25 Sep 2026 (E2): the stance became linear and the
swing a quintic Hermite whose end velocities match the stance, so the foot
velocity is continuous around the whole cycle (see vector_foot_trajectory).
"""

import math
import numpy as np

# Swing (foot-in-air) path shapes, selectable for comparison (literature notes:
# the swing trajectory survey Doc, 15 Dec 2026). Every profile
# moves the foot from -0.5 to +0.5 stride over the swing and returns
# (scale, height / step_height); the stance is the same constant-velocity line
# for all of them.
#   matched_quintic - default (E2): quintic Hermite whose end velocities equal the
#                     stance velocity + sin^2 lift; continuous foot velocity.
#   rectangular     - lift, carry, lower in three smoothstep segments (box-like).
#   trapezoidal     - lift and lower over 35 % of the swing each (cosine ramps) while the
#                     foot already moves forward: slanted sides, flat top. Same idea as
#                     rectangular (clearance near the footholds) at ~60 % of its cycle
#                     stretch (x1.48 vs x2.55, offline sweep 15 Dec 2026).
#   sinusoidal      - half ellipse: x = -0.5 cos(pi t), z = sin(pi t).
#   cycloid         - composite cycloid (Sakakibara): zero velocity and
#                     acceleration at lift-off and touch-down.
#   bezier          - degree-8 Bezier with a backswing at lift-off and a
#                     retraction before touch-down (MIT Cheetah / OpenSHC style).
#   matched_flat    - (19 Dec 2026) stance-matched ends like matched_quintic, but cosine ramps
#                     over 25 % of the swing to a constant mid-swing speed: the peak foot speed
#                     is 1.67 instead of 2.75 x stride / swing time (Tripod), so the same servo
#                     allows a shorter cycle. Cost: higher foot acceleration. sin^2 lift.
# Only matched_quintic is covered by the cadence table (cadence.py): the others
# leave and meet the ground at zero foot velocity, so the feet drag briefly against
# the stance legs, and their peak joint speeds differ - use them in simulation for
# comparison, not on the real robot without re-checking the joint speeds.
SWING_PROFILES = ("matched_quintic", "rectangular", "trapezoidal", "sinusoidal", "cycloid", "bezier", "matched_flat")


def smoothstep5(phase: float) -> float:
    if not 0 <= phase <= 1:
        raise ValueError("phase must be in [0,1]")
    return 10 * phase**3 - 15 * phase**4 + 6 * phase**5


def swing_profile(time: float, end_velocity: float) -> float:
    """Quintic Hermite -0.5 -> +0.5 on time in [0, 1] with the given velocity at both
    ends (units: stride per unit swing time) and zero end acceleration."""
    t = time
    t3, t4, t5 = t**3, t**4, t**5
    h_p0 = 1 - 10 * t3 + 15 * t4 - 6 * t5
    h_v0 = t - 6 * t3 + 8 * t4 - 3 * t5
    h_p1 = 10 * t3 - 15 * t4 + 6 * t5
    h_v1 = -4 * t3 + 7 * t4 - 3 * t5
    return -0.5 * h_p0 + 0.5 * h_p1 + end_velocity * (h_v0 + h_v1)


FLAT_RAMP = 0.25   # matched_flat: share of the swing used to reach the constant speed


def flat_swing_profile(time: float, end_velocity: float) -> float:
    """-0.5 -> +0.5 on time in [0, 1]: end_velocity -> cosine ramp -> constant speed -> back."""
    r, v = FLAT_RAMP, end_velocity
    top = (1.0 - v * r) / (1.0 - r)
    t = min(time, 1.0 - time)
    if t <= r:
        x = v * t + (top - v) * (t / 2.0 - r / (2.0 * math.pi) * math.sin(math.pi * t / r))
    else:
        x = v * r + (top - v) * r / 2.0 + top * (t - r)
    return x - 0.5 if time <= 0.5 else 0.5 - x


_BEZIER_POINTS = np.array((
    (-0.5, 0.0), (-0.5, 0.0), (-0.8, 0.0), (-0.8, 1.0), (0.0, 1.0),
    (0.8, 1.0), (0.8, 0.0), (0.5, 0.0), (0.5, 0.0),
))
_BEZIER_WEIGHTS = np.array([math.comb(8, i) for i in range(9)], dtype=float)


def _bezier(time: float) -> tuple[float, float]:
    i = np.arange(9)
    basis = _BEZIER_WEIGHTS * time**i * (1.0 - time) ** (8 - i)
    x, z = basis @ _BEZIER_POINTS
    return float(x), float(z)


_BEZIER_APEX = _bezier(0.5)[1]  # normalises the apex to 1


def swing_shape(profile: str, time: float, duty_factor: float) -> tuple[float, float]:
    """(stride scale -0.5 -> +0.5, height as a fraction of step_height) at swing time [0, 1]."""
    if profile == "matched_quintic":
        return swing_profile(time, -(1.0 - duty_factor) / duty_factor), math.sin(math.pi * time) ** 2
    if profile == "matched_flat":
        return (flat_swing_profile(time, -(1.0 - duty_factor) / duty_factor),
                math.sin(math.pi * time) ** 2)
    if profile == "rectangular":
        if time < 0.25:
            return -0.5, smoothstep5(time / 0.25)
        if time < 0.75:
            return -0.5 + smoothstep5((time - 0.25) / 0.5), 1.0
        return 0.5, 1.0 - smoothstep5((time - 0.75) / 0.25)
    if profile == "trapezoidal":
        rise = 0.35
        if time < rise:
            height = (1.0 - math.cos(math.pi * time / rise)) / 2.0
        elif time > 1.0 - rise:
            height = (1.0 - math.cos(math.pi * (1.0 - time) / rise)) / 2.0
        else:
            height = 1.0
        return -0.5 + smoothstep5(time), height
    if profile == "sinusoidal":
        return -0.5 * math.cos(math.pi * time), math.sin(math.pi * time)
    if profile == "cycloid":
        scale = time - math.sin(2.0 * math.pi * time) / (2.0 * math.pi) - 0.5
        if time < 0.5:
            height = 2.0 * (time - math.sin(4.0 * math.pi * time) / (4.0 * math.pi))
        else:
            height = 2.0 * (1.0 - time + math.sin(4.0 * math.pi * time) / (4.0 * math.pi))
        return scale, height
    if profile == "bezier":
        x, z = _bezier(time)
        return x, z / _BEZIER_APEX
    raise ValueError(f"unknown swing profile '{profile}' ({' | '.join(SWING_PROFILES)})")


def vector_foot_trajectory(
    phase: float, stride_xy, step_height: float, duty_factor: float,
    profile: str = "matched_quintic",
) -> np.ndarray:
    """Return a body-frame XYZ offset for a two-dimensional stride vector."""
    if profile not in SWING_PROFILES:
        raise ValueError(f"unknown swing profile '{profile}' ({' | '.join(SWING_PROFILES)})")
    if not 0 < duty_factor < 1:
        raise ValueError("duty_factor must be in (0,1)")
    stride = np.asarray(stride_xy, dtype=float)
    if stride.shape != (2,) or not np.all(np.isfinite(stride)):
        raise ValueError("stride_xy must contain two finite values")
    if not math.isfinite(step_height) or step_height < 0:
        raise ValueError("step_height must be finite and non-negative")
    normalized = phase % 1.0
    if normalized < duty_factor:
        # Stance: constant velocity (linear in phase). Every stance foot must move
        # at the same velocity relative to the body, otherwise the feet on the
        # ground push against each other. The earlier quintic (smoothstep) stance
        # profile was only consistent for Tripod, whose stance legs are in phase;
        # in Ripple/Wave the stance feet moved at 0 ... 1.875 x the mean speed at
        # the same instant (E2 quick run 25 Sep 2026: Ripple walked at 140 % of the
        # command, Wave at 75 % with 20 mm drift per 0.5 m, only ~3 of 4-5 stance
        # feet in contact, joint torques at the servo limit). The swing below starts
        # and ends with this same velocity, so the foot velocity stays continuous.
        time = normalized / duty_factor
        scale = 0.5 - time
        height = 0.0
    else:
        # Swing: quintic Hermite from -0.5 to +0.5 stride whose end velocities equal
        # the stance velocity (d scale / d time = -(1 - duty) / duty in swing time),
        # zero end accelerations. The foot therefore leaves and meets the ground
        # moving exactly like the other stance feet: no foot drags at lift-off or
        # touch-down while the new stance legs already push (with a zero-velocity
        # swing end, Tripod lost ~10 % speed and joint torques spiked at every
        # tripod change - E2 quick run 25 Sep 2026). Cost: a higher mid-swing
        # speed (x 2.75 / 1.875 for Tripod, x 2.31 / 1.875 Ripple, x 2.05 / 1.875
        # Wave) and a small backward overshoot at the swing ends - the per-gait
        # cycle times in gait.yaml keep the joint speed under the servo limit.
        # Other profiles: see SWING_PROFILES / swing_shape.
        time = (normalized - duty_factor) / (1.0 - duty_factor)
        scale, lift = swing_shape(profile, time, duty_factor)
        height = step_height * lift
    return np.array((stride[0] * scale, stride[1] * scale, height))
