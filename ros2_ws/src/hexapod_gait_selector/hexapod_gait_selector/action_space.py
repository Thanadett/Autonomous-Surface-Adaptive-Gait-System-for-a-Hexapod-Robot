"""Action space of the decision model (AI pipeline, agreed 18 Dec 2026).

  gait          tripod | ripple | wave                          (discrete)
  stance_m      body height 85-135 mm                           (continuous)
  step_m        step (swing apex) height 15-35 mm               (continuous)
  speed_frac    30-100 % of that gait's top speed in that posture (continuous)

Bounds = the real robot's limits (body >= 85 mm, step <= 35 mm; real_constraints mode).
The top speed falls with a high step / unusual body height (the gait cycle stretches,
hexapod_locomotion/cadence.py), so the speed is a fraction of what the chosen posture
allows, never a raw m/s the posture cannot reach.
"""
from __future__ import annotations

import itertools
import math
import os
from dataclasses import dataclass

import numpy as np

GAITS = ("tripod", "ripple", "wave")
DUTY = {"tripod": 0.5, "ripple": 2.0 / 3.0, "wave": 5.0 / 6.0}


def _gait_constants() -> tuple:
    """(name, cycle times, max stride, max forward speed) of the walking gait in use.

    HEXAPOD_GAIT_CONFIG = a file of hexapod_locomotion/config, set by the launch files
    (gait_config:=...) and scripts/run_e2.sh, so the selector, the runner and the training see
    the same top speeds as locomotion_node. Unset or gait.yaml: the original 50 mm gait.
    """
    name = os.environ.get("HEXAPOD_GAIT_CONFIG", "") or "gait.yaml"
    if name == "gait.yaml":
        return name, {"tripod": 0.95, "ripple": 1.30, "wave": 2.40}, 0.05, 0.10, ""
    import yaml
    from ament_index_python.packages import get_package_share_directory
    path = os.path.join(get_package_share_directory("hexapod_locomotion"), "config", name)
    with open(path, encoding="utf-8") as handle:
        q = yaml.safe_load(handle)["locomotion_node"]["ros__parameters"]
    return (name, {g: float(q[f"cycle_time_{g}_s"]) for g in GAITS}, float(q["max_stride_m"]),
            float(q["max_linear_x_m_s"]), str(q.get("ripple_variant", "") or ""))


GAIT_CONFIG, CYCLE_S, MAX_STRIDE_M, MAX_LINEAR_M_S, RIPPLE_VARIANT = _gait_constants()
if RIPPLE_VARIANT:
    DUTY["ripple"] = {"mid_a": 7 / 12, "mid_b": 3 / 4}[RIPPLE_VARIANT]   # hexapod_locomotion/ripple_gait.py
# What a trained model depends on: variants of a gait with the same key can share a model.
GAIT_KEY = ",".join(f"{v:g}" for v in (*(CYCLE_S[g] for g in GAITS), MAX_STRIDE_M, MAX_LINEAR_M_S)) + (f",{RIPPLE_VARIANT}" if RIPPLE_VARIANT else "")


@dataclass(frozen=True)
class ActionBounds:
    stance_m: tuple = (0.085, 0.135)
    step_m: tuple = (0.015, 0.035)
    speed_frac: tuple = (0.30, 1.00)


BOUNDS = ActionBounds()


def cadence_scale(gait: str, stance_m: float, step_m: float) -> float:
    try:
        from hexapod_locomotion.cadence import cadence_scale as k
    except ImportError:   # selector installed without the locomotion package: no stretch
        return 1.0
    return k(gait, stance_m, step_m)


def top_speed(gait: str, stance_m: float, step_m: float, cycles: dict | None = None) -> float:
    """Forward speed at which the stride reaches max_stride (m/s), capped at max_linear_x."""
    cycle = (cycles or CYCLE_S)[gait]
    return min(MAX_LINEAR_M_S, MAX_STRIDE_M / (DUTY[gait] * cycle * cadence_scale(gait, stance_m, step_m)))


def speed_m_s(gait: str, stance_m: float, step_m: float, frac: float, cycles: dict | None = None) -> float:
    return float(frac) * top_speed(gait, stance_m, step_m, cycles)


def max_step_at(stance_m: float, bounds: ActionBounds = BOUNDS) -> float:
    """Highest step the legs reach at this body height. Long strides (gait_fast90) lose body 85 /
    step 35 mm (no IK solution, offline planner sweep 19 Dec 2026): 30 mm at 85, 35 from 90 mm."""
    if GAIT_CONFIG == "gait.yaml":
        return bounds.step_m[1]
    return min(bounds.step_m[1], 0.030 + max(0.0, stance_m - 0.085))


def lhs(n: int, dims: int, rng: np.random.Generator) -> np.ndarray:
    """Latin hypercube in [0, 1)^dims: every dimension hits each of n strata once."""
    u = (rng.random((n, dims)) + np.arange(n)[:, None]) / n
    for d in range(dims):
        u[:, d] = u[rng.permutation(n), d]
    return u


def sample_actions(n: int, rng: np.random.Generator, bounds: ActionBounds = BOUNDS) -> list[dict]:
    """n space-filling actions: a 4-D Latin hypercube, the first dimension mapped to the gait
    (so the gaits are balanced to within one), the others to the continuous ranges."""
    u = lhs(n, 4, rng)
    out = []
    for row in u:
        gait = GAITS[min(2, int(row[0] * 3))]
        stance = round(bounds.stance_m[0] + row[1] * (bounds.stance_m[1] - bounds.stance_m[0]), 4)
        step = round(bounds.step_m[0] + row[2] * (bounds.step_m[1] - bounds.step_m[0]), 4)
        out.append({
            "gait": gait,
            "stance_m": stance,
            "step_m": round(min(step, max_step_at(stance, bounds)), 4),
            "speed_frac": round(bounds.speed_frac[0] + row[3] * (bounds.speed_frac[1] - bounds.speed_frac[0]), 3),
        })
    return out


def candidate_grid(bounds: ActionBounds = BOUNDS, stance_n: int = 6, step_n: int = 5, frac_n: int = 8) -> list[dict]:
    """The actions the policy chooses among (per gait): a regular grid over the bounds."""
    stances = np.linspace(*bounds.stance_m, stance_n)
    steps = np.linspace(*bounds.step_m, step_n)
    fracs = np.linspace(*bounds.speed_frac, frac_n)
    return [{"gait": g, "stance_m": float(s), "step_m": float(h), "speed_frac": float(f)}
            for g, s, h, f in itertools.product(GAITS, stances, steps, fracs) if h <= max_step_at(s, bounds) + 1e-9]


def normalise_action(action: dict, bounds: ActionBounds = BOUNDS) -> np.ndarray:
    """Continuous part -> [-1, 1]^3 (the model's input scaling)."""
    def scale(value, lo_hi):
        lo, hi = lo_hi
        return 2.0 * (float(value) - lo) / (hi - lo) - 1.0
    return np.array((scale(action["stance_m"], bounds.stance_m), scale(action["step_m"], bounds.step_m),
                     scale(action["speed_frac"], bounds.speed_frac)))


def in_bounds(action: dict, bounds: ActionBounds = BOUNDS, tol: float = 1e-6) -> bool:
    return (action.get("gait") in GAITS
            and bounds.stance_m[0] - tol <= action["stance_m"] <= bounds.stance_m[1] + tol
            and bounds.step_m[0] - tol <= action["step_m"] <= bounds.step_m[1] + tol
            and bounds.speed_frac[0] - tol <= action["speed_frac"] <= bounds.speed_frac[1] + tol
            and math.isfinite(action["stance_m"] + action["step_m"] + action["speed_frac"]))
