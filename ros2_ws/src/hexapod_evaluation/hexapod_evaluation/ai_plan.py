"""AI pipeline plans (18 Dec 2026): data collection and closed-loop evaluation in Gazebo.

The simulation mirrors the procedure planned for the real robot
(2026-12-04_ai_data_plan.md, H3 / H4-H6), so every problem shows up here first:

  collect (ai_collect.yaml)   per terrain, `actions_per_terrain` actions from a Latin
                              hypercube over the safe action set (action_space.py); one
                              trial each: stand at the start, record the context from the
                              depth camera, walk with that action, log the reward
                              components. -> e2_trials.csv = the bandit dataset
  evaluate (ai_eval.yaml)     terrains NOT in the training set; per terrain the policies
                                ai     - AUTO, the trained model (gait + posture + speed)
                                rule   - AUTO, rule-based gait at the nominal posture
                                fixed_<gait> - one gait, nominal posture, fixed speed fraction
                              n repetitions each

  grid (h1_safe_set.yaml,     the H1 / H3 procedure of the hardware plan on a coarse posture
        h3_dataset.yaml)      grid: every terrain x gait x posture (body x step) x `reps`
                              repetitions; speed "top" (H1) or "stratified" (H3: rep k of K
                              draws its speed fraction from the k-th of K equal slices of
                              30-100 %, so the repetitions cover the speed range). H3 options:
                                safe_set_from: <H1 results>   drop (gait, posture) pairs H1 failed
                                ramps_from_h2: <H2 results>   ramp angles = 1/3, 2/3, 3/3 of the
                                    steepest angle H2 passed per (friction, direction), rounded
                                    down to 5 deg

A condition is the runner's usual dict plus "policy" ("fixed" | "ai" | "rule"),
"speed_frac", "distance_m" (per terrain type) and "terrain" (a label).
"""
from __future__ import annotations

import csv
import glob
import json
import math
import os

import numpy as np

from hexapod_gait_selector.action_space import sample_actions, speed_m_s

DEFAULT_DISTANCE = {"flat": 0.6, "patch": 0.6, "ramp": 0.5, "obstacle": 0.8, "rough": 0.6}


def terrain_label(scenario: dict) -> str:
    kind = scenario.get("type", "flat")
    if kind == "flat":
        return "flat"
    if kind == "patch":
        return f"patch_mu{scenario['mu']:g}"
    if kind == "ramp":
        down = "dn" if scenario.get("direction", "up") == "down" else ""
        return f"ramp{down}{scenario['angle_deg']:g}_mu{scenario.get('mu', 0.8):g}"
    if kind == "obstacle":
        return f"obst{scenario['height_m'] * 1000:.0f}"
    if kind == "course":
        return f"course_{scenario['name']}"
    if kind == "rough":
        span = (f"{scenario['min_m'] * 1000:.0f}-{scenario['amp_m'] * 1000:.0f}" if "min_m" in scenario
                else f"{scenario['amp_m'] * 1000:.0f}")
        return f"rough{span}_s{int(scenario.get('seed', 0))}"
    raise ValueError(f"unknown terrain {kind!r}")


def _distance(plan: dict, scenario: dict) -> float:
    if scenario.get("type") == "course" and "layout" in scenario:
        from .scenario import course_layout
        return float(course_layout(scenario, (0.0, 0.0), "x")["course_length_m"])
    if scenario.get("type") == "course":   # the whole course (scenario.course computes the same)
        a = math.radians(float(scenario["ramp_deg"]))
        fillet = float(scenario.get("fillet_run_m", 0.0)) * math.cos(math.radians(float(scenario.get("fillet_deg", 15.0))))
        return (float(scenario.get("ramp_run_m", 0.6)) * math.cos(a) + fillet + float(scenario.get("flat1_m", 0.5))
                + float((scenario.get("rough") or {}).get("length_m", 0.6)) + float(scenario.get("flat2_m", 0.5)))
    table = dict(DEFAULT_DISTANCE, **(plan.get("distances_m") or {}))
    return float(table[scenario.get("type", "flat")])


def _fixed(plan, scenario, index, k, action, prefix) -> dict:
    gait, stance, step, frac = action["gait"], action["stance_m"], action["step_m"], action["speed_frac"]
    label = terrain_label(scenario)
    return {"name": f"{prefix}{index:02d}_{label}_a{k:02d}", "group": label, "terrain": label,
            "policy": "fixed", "gait": gait, "stance": stance, "step": step, "speed_frac": frac,
            "speed": round(speed_m_s(gait, stance, step, frac), 4), "label": f"{gait}",
            "posture_control": bool(plan.get("posture_control", True)), "scenario": dict(scenario),
            "distance_m": _distance(plan, scenario)}


def collect_conditions(plan: dict) -> list[dict]:
    """Every terrain x its own Latin-hypercube action sample (seeded per terrain, so adding
    a terrain to the plan does not change the actions of the others)."""
    n = int(plan["actions_per_terrain"])
    seed = int(plan.get("action_seed", 7))
    out = []
    for index, scenario in enumerate(plan["terrains"]):
        rng = np.random.default_rng([seed, index])
        for k, action in enumerate(sample_actions(n, rng)):
            out.append(_fixed(plan, scenario, index, k, action, "c"))
    # posture grid (user, 18 Dec 2026): does body / step height matter? Every gait x posture x
    # speed fraction once on one terrain - appended after the LHS part, names "p..."
    # posture_grid: one block (dict) or several (list); a block has "terrain" or "terrains"
    grids = plan.get("posture_grid") or []
    for grid in [grids] if isinstance(grids, dict) else grids:
        for scenario in grid.get("terrains") or [grid["terrain"]]:
            scenario = dict(scenario)
            for gait in grid.get("gaits", ["tripod", "ripple", "wave"]):
                for stance, step in grid["postures"]:
                    for frac in grid["speed_fracs"]:
                        # "repeats": extra runs of a cell already run once (names ..._r2, _r3 ...)
                        for rep in grid.get("repeats") or [1]:
                            action = {"gait": gait, "stance_m": float(stance), "step_m": float(step),
                                      "speed_frac": float(frac)}
                            cond = _fixed(plan, scenario, 0, 0, action, "p")
                            cond["name"] = (f"p_{cond['terrain']}_{gait}_b{stance * 1000:.0f}_s{step * 1000:.0f}"
                                            f"_v{frac * 100:.0f}" + (f"_r{rep}" if rep > 1 else ""))
                            out.append(cond)
    return out


def eval_conditions(plan: dict) -> list[dict]:
    nominal = plan.get("nominal", {"stance_m": 0.10, "step_m": 0.02, "speed_frac": 0.7})
    out = []
    for index, scenario in enumerate(plan["terrains"]):
        label = terrain_label(scenario)
        for policy in plan["policies"]:
            base = {"group": label, "terrain": label, "scenario": dict(scenario),
                    "posture_control": bool(plan.get("posture_control", True)),
                    "distance_m": _distance(plan, scenario)}
            if policy in ("ai", "rule"):
                out.append(dict(base, name=f"e{index:02d}_{label}_{policy}", policy=policy, label=policy,
                                gait="auto", stance=nominal["stance_m"], step=nominal["step_m"],
                                speed=None, speed_frac=None))
            elif policy.startswith("fixed_"):
                gait = policy.split("_", 1)[1]
                action = dict(nominal, gait=gait)
                cond = _fixed(plan, scenario, index, 0, action, "e")
                cond.update(name=f"e{index:02d}_{label}_{policy}", label=policy)
                out.append(cond)
            else:
                raise ValueError(f"unknown policy {policy!r}")
    return out


def _read_trials(folder: str) -> list[dict]:
    rows = []
    for path in sorted(glob.glob(os.path.join(folder, "**", "e2_trials.csv"), recursive=True)):
        with open(path, encoding="utf-8") as handle:
            rows += list(csv.DictReader(handle))
    if not rows:
        raise FileNotFoundError(f"no e2_trials.csv under {folder!r} (run that experiment first)")
    return rows


def _truthy(value) -> bool:
    return str(value).strip().lower() in ("true", "1")


def safe_set(folder: str, min_speed_ratio: float = 0.8) -> dict[tuple, bool]:
    """H1 result per (gait, stance mm, step mm): passes when EVERY repetition succeeded
    (no fall, goal in time) at >= 80 % of the commanded speed (the H1 criterion)."""
    out: dict[tuple, bool] = {}
    for row in _read_trials(folder):
        key = (row["gait"], round(float(row["stance_m"]) * 1000), round(float(row["step_m"]) * 1000))
        try:
            ratio = float(row.get("speed_ratio"))
        except (TypeError, ValueError):
            ratio = math.nan
        ok = _truthy(row.get("success")) and math.isfinite(ratio) and ratio >= min_speed_ratio
        out[key] = out.get(key, True) and ok
    return out


def h2_max_angles(folder: str) -> dict[tuple, float]:
    """Steepest ramp angle passed in H2 per (mu, direction), over every gait and posture:
    an angle passes for a ladder group when all its trials there succeeded."""
    groups: dict[tuple, dict[float, list[bool]]] = {}
    for row in _read_trials(folder):
        scenario = json.loads(row["scenario"]) if row.get("scenario") else {}
        if scenario.get("type") != "ramp":
            continue
        key = (row.get("group", ""), float(scenario.get("mu", 0.8)), scenario.get("direction", "up"))
        groups.setdefault(key, {}).setdefault(float(scenario["angle_deg"]), []).append(_truthy(row.get("success")))
    best: dict[tuple, float] = {}
    for (_, mu, direction), angles in groups.items():
        passed = [a for a, results in angles.items() if results and all(results)]
        if passed:
            best[(mu, direction)] = max(best.get((mu, direction), 0.0), max(passed))
    return best


def _grid_terrains(plan: dict) -> list[dict]:
    terrains = [dict(t) for t in plan.get("terrains", [])]
    ramps = plan.get("ramps_from_h2")
    if ramps:
        best = h2_max_angles(ramps["results"])
        levels = int(ramps.get("levels", 3))
        for mu in ramps["mu"]:
            for direction in ramps.get("directions", ["up", "down"]):
                top = best.get((float(mu), direction))
                if not top:
                    continue
                angles = sorted({5.0 * math.floor(top * k / levels / 5.0) for k in range(1, levels + 1)} - {0.0})
                terrains += [{"type": "ramp", "angle_deg": a, "mu": float(mu), "direction": direction}
                             for a in angles]
    return terrains


def grid_conditions(plan: dict) -> list[dict]:
    """H1 / H3: terrain x gait x posture x repetition (one condition per repetition, n = 1)."""
    from hexapod_gait_selector.action_space import GAITS
    reps = int(plan.get("reps", 3))
    speed_mode = plan.get("speed", "top")
    lo, hi = (float(v) for v in plan.get("speed_frac_range", (0.30, 1.00)))
    safe = safe_set(plan["safe_set_from"]) if plan.get("safe_set_from") else None
    rng = np.random.default_rng(int(plan.get("action_seed", 3)))
    out, dropped = [], []
    for index, scenario in enumerate(_grid_terrains(plan)):
        for gait in plan.get("gaits", GAITS):
            for stance in plan["stances_m"]:
                for step in plan["steps_m"]:
                    key = (gait, round(stance * 1000), round(step * 1000))
                    if safe is not None and not safe.get(key, False):
                        dropped.append(key)
                        continue
                    for k in range(reps):
                        frac = 1.0 if speed_mode == "top" else lo + (hi - lo) * (k + rng.random()) / reps
                        action = {"gait": gait, "stance_m": float(stance), "step_m": float(step),
                                  "speed_frac": round(frac, 3)}
                        cond = _fixed(plan, scenario, index, 0, action, "g")
                        cond["name"] = (f"g{index:02d}_{cond['terrain']}_{gait}_b{key[1]}_s{key[2]}_r{k + 1}")
                        out.append(cond)
    if dropped:
        print(f"safe set ({plan['safe_set_from']}): {len(set(dropped))} (gait, body, step) not in H1's safe set - "
              f"left out: {sorted(set(dropped))}", flush=True)
    order = plan.get("order", "shuffle")
    if order == "shuffle":   # randomised within each terrain (the plan's block design)
        blocks: dict[str, list] = {}
        for cond in out:
            blocks.setdefault(cond["terrain"], []).append(cond)
        out = [c for block in blocks.values() for c in (block[i] for i in rng.permutation(len(block)))]
    return out


def switch_conditions(plan: dict) -> list[dict]:
    """H3b: terrain transitions x moment of the gait switch (plan key "transitions").

    timing: before / at / after = the front feet are one cycle of the first gait ahead of the
    boundary, on it, or one cycle past it; none = first gait all the way; all = second gait all
    the way. The operator speed changes with the gait (each gait's own top speed x speed_frac)."""
    out = []
    stance, step = (float(v) for v in plan.get("nominal_posture", (0.10, 0.02)))
    frac = float(plan.get("speed_frac", 0.98))
    for t in plan["transitions"]:
        scenario = {"type": "course", "name": t["name"], "mu": float(t.get("mu", 0.8)),
                    "end_margin_m": float(t.get("end_margin_m", 0.1)), "layout": t["layout"]}
        speeds = {g: round(speed_m_s(g, stance, step, frac), 4) for g in (t["from"], t["to"])}
        for timing in plan["timings"]:
            gait = t["to"] if timing == "all" else t["from"]
            switch = None
            if timing in ("before", "at", "after"):
                switch = {"to": t["to"], "speed": speeds[t["to"]], "boundary_m": float(t["boundary_m"]),
                          "timing": timing, "cycles": {"before": -1.0, "at": 0.0, "after": 1.0}[timing]}
            out.append({"name": f"x_{t['name']}_{timing}", "group": t["name"], "terrain": f"course_{t['name']}",
                        "policy": "fixed", "gait": gait, "stance": stance, "step": step, "speed_frac": frac,
                        "speed": min(speeds.values()), "command_speed": speeds[gait], "label": timing,
                        "posture_control": bool(plan.get("posture_control", True)), "scenario": scenario,
                        "distance_m": _distance(plan, scenario), "switch": switch,
                        "boundary_m": float(t["boundary_m"])})
    return out


def conditions(plan: dict) -> list[dict]:
    mode = plan.get("mode")
    if mode == "switch":
        return switch_conditions(plan)
    if mode == "collect":
        return collect_conditions(plan)
    if mode == "grid":
        return grid_conditions(plan)
    return eval_conditions(plan)
