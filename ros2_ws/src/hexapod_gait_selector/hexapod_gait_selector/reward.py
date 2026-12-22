"""Trial reward (AI pipeline): safety gate + weighted sum.

Version 2 (user, 18 Dec 2026): speed + NESM + slip + CoT, equal weights. Version 1
(speed + SSM + CoT) did not see what the robot should trade off: the static SSM does not
depend on the height of the CoM (a low body is not "more stable" by it on level ground) and
slip was not scored at all, so Wave's ~7x lower slip on ramps counted for nothing.

  fell                -> FALL_REWARD (below anything a trial without a fall can score)
  otherwise           -> w_speed * v_norm + w_nesm * nesm_norm - w_slip * slip_norm - w_cot * cot_norm

  v_norm    = speed / V_REF          speed = course length / time to cover it (a stopwatch on
                                     the real robot); a trial that does not reach the goal uses
                                     progress / time, i.e. it scores its low speed
  nesm_norm = NESM p5 / NESM_REF     5th percentile of the Normalized Energy Stability Margin:
                                     the CoM rise needed to tip the robot over an edge of the
                                     support polygon (metrics.nesm) - grows with a lower CoM and
                                     accounts for footholds at different heights
  slip_norm = slip per m / SLIP_REF  net sliding of the stance feet per metre walked
  cot_norm  = CoT / COT_REF          cost of transport (sim: mechanical joint work; real:
                                     electrical energy from the INA226 - a different scale,
                                     so COT_REF must be re-set from the robot's own data)

Speed / NESM are clipped to [-1, 1], slip / CoT to [0, 2], so one extreme trial cannot
dominate (a stalled trial's slip and CoT per metre blow up as the distance goes to 0).
Every component is stored per trial, so other weights are only a recomputation.
"""
from __future__ import annotations

import math

from .action_space import MAX_LINEAR_M_S

REWARD_VERSION = 2
V_REF = MAX_LINEAR_M_S   # tripod's top speed (max_linear_x): 0.10 m/s with gait.yaml, 0.144 with gait_fast90
NESM_REF = 0.04   # m, ~ the best flat-ground NESM p5 of ai_collect (Wave 42, Tripod 31 mm)
SLIP_REF = 0.40   # m/m, ~ twice the flat-ground median slip per metre of ai_collect (0.14-0.19)
COT_REF = 2.0     # -, twice the flat-ground median of S1 (~1.0)
FALL_REWARD = -2.0   # the worst non-fall score is now (-1 - 1 - 2 - 2) / 4 = -1.5
WEIGHTS = {"speed": 0.25, "nesm": 0.25, "slip": 0.25, "cot": 0.25}
COLUMNS = {"speed": "speed_m_s", "nesm": "nesm_p5_m", "slip": "slip_per_m", "cot": "cot"}


def _finite(value) -> float:
    try:
        value = float(value)
    except (TypeError, ValueError):
        return math.nan
    return value if math.isfinite(value) else math.nan


def components(speed_m_s, nesm_p5_m, slip_per_m, cot) -> dict:
    v, n, s, c = _finite(speed_m_s), _finite(nesm_p5_m), _finite(slip_per_m), _finite(cot)
    return {
        "r_speed": max(-1.0, min(1.0, v / V_REF)) if math.isfinite(v) else math.nan,
        "r_nesm": max(-1.0, min(1.0, n / NESM_REF)) if math.isfinite(n) else math.nan,
        "r_slip": max(0.0, min(2.0, s / SLIP_REF)) if math.isfinite(s) else math.nan,
        "r_cot": max(0.0, min(2.0, c / COT_REF)) if math.isfinite(c) else math.nan,
    }


def reward(fell: bool, speed_m_s, nesm_p5_m, slip_per_m, cot, weights: dict | None = None) -> float:
    if fell:
        return FALL_REWARD
    w = dict(WEIGHTS, **(weights or {}))
    parts = components(speed_m_s, nesm_p5_m, slip_per_m, cot)
    terms = [(w["speed"], parts["r_speed"]), (w["nesm"], parts["r_nesm"]),
             (-w["slip"], parts["r_slip"]), (-w["cot"], parts["r_cot"])]
    used = [(wt, val) for wt, val in terms if math.isfinite(val)]
    if not used:
        return math.nan
    # a missing component (e.g. no torque data -> CoT NaN) is left out, the rest re-weighted
    total_w = sum(abs(wt) for wt, _ in used)
    return sum(wt * val for wt, val in used) * (sum(abs(wt) for wt, _ in terms) / total_w)


def _truthy(value) -> bool:
    return str(value).strip().lower() in ("true", "1", "yes")


def components_from_row(row: dict) -> dict:
    return components(*(row.get(COLUMNS[k]) for k in ("speed", "nesm", "slip", "cot")))


def reward_from_row(row: dict, weights: dict | None = None) -> float:
    """Reward of one e2_trials.csv row (strings or numbers)."""
    return reward(_truthy(row.get("fell")), *(row.get(COLUMNS[k]) for k in ("speed", "nesm", "slip", "cot")),
                  weights=weights)
