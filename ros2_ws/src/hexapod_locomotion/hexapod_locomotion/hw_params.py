"""Hardware parameter sets (hexapod_bringup/config/hw_sets.yaml) and the hash that identifies
what a trial ran with (P0, 19 Dec 2026). No ROS imports: used by sim.launch.py and e2_runner."""
from __future__ import annotations

import hashlib
import json
import math
import xml.etree.ElementTree as ET

CONTROL_RATE_HZ = 50.0    # controllers_sim_real.yaml update_rate
# Only as overrides (P1 sensitivity): change of the total mass (kg), CoM shift along x (m)
TRIM_KEYS = {"mass_delta_kg": 0.6, "com_x_shift_m": 0.06}   # largest change accepted
LIMIT_KEYS = ("coxa_deg", "femur_deg", "tibia_deg")


def resolve(config: dict, name: str, overrides: dict | None = None) -> dict:
    """One set, with optional overrides (sensitivity runs: {servo_tau_s: 0.1}), validated."""
    sets = config["sets"]
    if name not in sets:
        raise ValueError(f"unknown hw_set '{name}' ({' | '.join(sets)})")
    params = dict(sets[name])
    for key, value in (overrides or {}).items():
        if key in TRIM_KEYS:
            if not abs(float(value)) <= TRIM_KEYS[key]:
                raise ValueError(f"{key} must be within +-{TRIM_KEYS[key]}")
        elif key not in params:
            raise ValueError(f"unknown hardware parameter '{key}' ({', '.join([*params, *TRIM_KEYS])})")
        params[key] = value
    for key, value in params.items():
        if key in LIMIT_KEYS:
            params[key] = [float(v) for v in value]
            if len(value) != 2 or not params[key][0] < params[key][1]:
                raise ValueError(f"{key} must be [lower, upper]")
        elif key in TRIM_KEYS:
            params[key] = float(value)
        elif key == "delay_ticks":
            params[key] = int(value)
        else:
            params[key] = float(value)
            if not (math.isfinite(params[key]) and params[key] > 0.0):
                raise ValueError(f"{key} must be positive")
    position_gain(params)
    return params


def position_gain(params: dict) -> float:
    """gz_ros2_control position_proportional_gain giving the lag servo_tau_s: 1 / (tau * rate).
    Two decimals, as in controllers_sim_real.yaml (0.03 s -> 0.67)."""
    gain = round(1.0 / (params["servo_tau_s"] * CONTROL_RATE_HZ), 2)
    if not 0.0 < gain <= 1.0:
        # above 1 the joint is told to overshoot its target within one control cycle
        raise ValueError(f"servo_tau_s {params['servo_tau_s']} is below one control cycle "
                         f"({1.0 / CONTROL_RATE_HZ:.3f} s) and cannot be simulated at {CONTROL_RATE_HZ:.0f} Hz")
    return gain


def model_signature(urdf: str) -> list:
    """What the physics sees of the URDF: inertials, collisions, joints, contact parameters.
    Leaves out visuals, sensors and file paths (the camera being on does not change the robot)."""
    root = ET.fromstring(urdf)
    flat = lambda e: ET.canonicalize(ET.tostring(e, encoding="unicode"), strip_text=True)  # noqa: E731
    out = []
    for link in root.findall("link"):
        out.append([link.get("name")] + [flat(e) for tag in ("inertial", "collision") for e in link.findall(tag)])
    out += [flat(joint) for joint in root.findall("joint")]
    for gazebo in root.findall("gazebo"):
        out += [[gazebo.get("reference"), e.tag, (e.text or "").strip()] for e in gazebo.iter()
                if e.tag in ("mu", "mu1", "mu2", "kp", "kd")]
    return out


def run_hash(params: dict, urdf: str, gait_config: dict) -> str:
    """12 hex digits over the hardware set, the robot model and the gait configuration."""
    text = json.dumps([params, model_signature(urdf), gait_config], sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]
