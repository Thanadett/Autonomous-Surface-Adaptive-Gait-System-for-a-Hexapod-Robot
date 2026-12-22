"""Offline checks on logged sim trials before the AI goes to the real robot (19 Dec 2026).

    ros2 run hexapod_evaluation ai_sim2real_check --data results/ai_collect --out results/ai_sim2real

D1  Can a reward from signals the real robot has replace reward v2, whose NESM and slip use
    Gazebo ground truth? Each candidate is recomputed for every trial and compared with v2
    within each terrain: Spearman rank correlation, the best gait, and the v2 reward given up
    by taking the candidate's best action instead of v2's (regret).
D2  Which context features does the model need? It is refitted with other feature sets and
    scored leave-one-terrain-out (LOTO) on reward v2.

Nothing is simulated and no input file is changed.

On-board signals as they will exist on the robot (limit switches confirmed 19 Dec 2026):
  NESM   attitude from the IMU estimate (att_est), feet and CoM from FK, support = the feet
         whose switch is closed (variants: latched_support). The log has measured joint angles, not commanded ones, so the
         angle error under load that an open-loop servo adds is NOT in this check.
  slip   distance walked / distance commanded, or slip_index (planned stance, switch open)
  contact is Gazebo's ideal sensor: no debounce, no missed contact on an inclined foot
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os

import numpy as np

from hexapod_gait_selector.action_space import GAITS, normalise_action
from hexapod_gait_selector.bandit import CONTEXT_KEYS, CONTEXT_SCALE, KernelBanditModel
from hexapod_gait_selector.reward import COT_REF, FALL_REWARD, NESM_REF, SLIP_REF, V_REF, reward_from_row
from hexapod_kinematics import WholeBodyModel

from .metrics import TrialSamples, body_quantities, foot_radius_from_urdf, measured_nesm

RHO_PASS = 0.8         # D1 criterion of the plan
MIN_TRIALS = 8         # terrains with fewer scored trials are left out of D1


def _f(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def _clip(value: float, low: float, high: float) -> float:
    return min(high, max(low, value)) if math.isfinite(value) else math.nan


def ranks(values) -> np.ndarray:
    """Average ranks (ties share their mean rank)."""
    values = np.asarray(values, float)
    _, inverse, counts = np.unique(values, return_inverse=True, return_counts=True)
    last = np.cumsum(counts)
    return (last - (counts - 1) / 2.0)[inverse]


def spearman(a, b) -> float:
    ra, rb = ranks(a), ranks(b)
    if np.std(ra) == 0 or np.std(rb) == 0:
        return math.nan
    return float(np.corrcoef(ra, rb)[0, 1])


def rpy_quat(roll: float, pitch: float) -> tuple:
    """Quaternion (x, y, z, w) of a roll / pitch attitude, yaw 0 (does not matter to NESM)."""
    cr, sr = math.cos(roll / 2), math.sin(roll / 2)
    cp, sp = math.cos(pitch / 2), math.sin(pitch / 2)
    return sr * cp, cr * sp, -sr * sp, cr * cp


def window(samples: TrialSamples, row: dict) -> slice | None:
    """Same measurement window as metrics.evaluate (warm-up end .. + window_s)."""
    start, length = _f(row.get("t_command")) + _f(row.get("warmup_s")), _f(row.get("window_s"))
    after = np.nonzero(samples.t >= start)[0] if math.isfinite(start) else np.zeros(0)
    if after.size == 0 or not math.isfinite(length):
        return None
    i0 = int(after[0])
    end = int(np.nonzero(samples.t <= samples.t[i0] + length + 1e-6)[0][-1])
    return slice(i0, max(end, i0 + 1) + 1)


def latched_support(contact: np.ndarray, swing_plan: np.ndarray) -> np.ndarray:
    """A foot supports from the moment its switch closes until the switch is open AND the plan
    has it in swing. A stance foot that is unloaded for an instant (the body rocks by ~0.1 deg
    on 4-6 stiff legs) stays in; a planned stance foot that has not landed yet does not count."""
    out = contact.copy()
    for k in range(1, len(out)):
        out[k] |= out[k - 1] & ~swing_plan[k]
    return out


def onboard_nesm(samples: TrialSamples, row: dict, model: WholeBodyModel, radius: float) -> dict:
    """NESM p5 without ground truth, for three definitions of the supporting feet."""
    w = window(samples, row)
    if w is None or not np.all(np.isfinite(samples.att_est[w])):
        return {}
    n = w.stop - w.start
    cut = TrialSamples(t=samples.t[w], pos=np.zeros((n, 3)), q=samples.q[w], qd=samples.qd[w], tau=samples.tau[w],
                       quat=np.array([rpy_quat(*a) for a in samples.att_est[w]]), contact=samples.contact[w])
    centres, _, com = body_quantities(cut, model)
    out = {}
    for name, support in (("switch", samples.contact[w]), ("plan", ~samples.swing_plan[w]),
                          ("latch", latched_support(samples.contact, samples.swing_plan)[w])):
        values = measured_nesm(com, centres, support, radius)
        values = values[np.isfinite(values)]
        out[name] = float(np.percentile(values, 5)) if values.size else math.nan
    return out


def load(folder: str) -> list[dict]:
    with open(os.path.join(folder, "e2_robot.urdf"), encoding="utf-8") as handle:
        xml = handle.read()
    model, radius = WholeBodyModel.from_urdf(xml), foot_radius_from_urdf(xml)
    with open(os.path.join(folder, "e2_trials.csv"), encoding="utf-8") as handle:
        rows = [r for r in csv.DictReader(handle) if r.get("policy", "fixed") == "fixed"]
    for row in rows:
        path = os.path.join(folder, "samples", row["trial"] + ".npz")
        values = onboard_nesm(TrialSamples.load(path), row, model, radius) if os.path.exists(path) else {}
        row.update({f"_nesm_{k}": values.get(k, math.nan) for k in ("switch", "plan", "latch")})
        row["_v2"] = reward_from_row(row)
        # distance not covered, as a share of the commanded distance (walking too far is not slip)
        row["_lost"] = max(0.0, 1.0 - _f(row.get("speed_ratio"))) if math.isfinite(_f(row.get("speed_ratio"))) else math.nan
    return rows


# -- D1 ---------------------------------------------------------------------------
def candidates(rows: list[dict]) -> dict:
    """name -> function(row) -> reward. Scales follow reward.py's rule: NESM as v2, slip twice
    the flat-ground median, fixed before looking at any correlation."""
    flat = [r for r in rows if r["terrain"].startswith("patch")]
    index_ref = 2.0 * float(np.nanmedian([_f(r.get("walk_slip_index_mean")) for r in flat]))
    lost_ref = 0.5     # flat-ground median is 0 (the robot covers the commanded distance)

    def total(row, nesm, slips) -> float:
        if str(row.get("fell")).lower() == "true":
            return FALL_REWARD
        parts = [(1, _clip(_f(row["speed_m_s"]) / V_REF, -1, 1)), (-1, _clip(_f(row["cot"]) / COT_REF, 0, 2))]
        if nesm is not None:
            parts.append((1, _clip(nesm / NESM_REF, -1, 1)))
        if slips:
            parts.append((-1, float(np.mean([_clip(s, 0, 2) for s in slips]))))
        return float(np.mean([sign * value for sign, value in parts]))   # NaN if any part is missing

    def index(r):
        return _f(r.get("walk_slip_index_mean")) / index_ref

    def lost(r):
        return r["_lost"] / lost_ref

    out = {
        "speed + CoT (reward v2 on the robot as it is now)": lambda r: total(r, None, []),
        "+ NESM (switches)": lambda r: total(r, r["_nesm_switch"], []),
        "+ NESM (planned stance)": lambda r: total(r, r["_nesm_plan"], []),
        "+ NESM (latched switches)": lambda r: total(r, r["_nesm_latch"], []),
        "+ NESM (latched switches) + distance ratio": lambda r: total(r, r["_nesm_latch"], [lost(r)]),
        "+ NESM (latched switches) + slip_index": lambda r: total(r, r["_nesm_latch"], [index(r)]),
        "+ NESM (latched switches) + both slip proxies": lambda r: total(r, r["_nesm_latch"], [lost(r), index(r)]),
        # where is information lost: one ground-truth term put back at a time
        "[v2 without slip]": lambda r: total(r, _f(r["nesm_p5_m"]), []),
        "[v2 with slip replaced by distance ratio]": lambda r: total(r, _f(r["nesm_p5_m"]), [lost(r)]),
        "[v2 with NESM replaced by latched switches]": lambda r: total(r, r["_nesm_latch"], [_f(r["slip_per_m"]) / SLIP_REF]),
    }
    return out


def action_key(row: dict) -> tuple:
    return row["gait"], row["stance_m"], row["step_m"], row["speed_frac"]


def compare(rows: list[dict], score) -> list[dict]:
    out = []
    for terrain in sorted({r["terrain"] for r in rows}):
        pairs = [(r, r["_v2"], score(r)) for r in rows if r["terrain"] == terrain]
        pairs = [p for p in pairs if math.isfinite(p[1]) and math.isfinite(p[2])]
        # every action failed the same way: there is no order to compare
        if len(pairs) < MIN_TRIALS or len({round(p[1], 6) for p in pairs}) < 3:
            continue

        def means(key, column):
            groups: dict = {}
            for p in pairs:
                groups.setdefault(key(p[0]), []).append(p[column])
            return {k: float(np.mean(v)) for k, v in groups.items()}

        gait_v2, gait_new = means(lambda r: r["gait"], 1), means(lambda r: r["gait"], 2)
        act_v2, act_new = means(action_key, 1), means(action_key, 2)
        best_v2, best_new = max(gait_v2, key=gait_v2.get), max(gait_new, key=gait_new.get)
        out.append({"terrain": terrain, "n": len(pairs), "rho": spearman([p[1] for p in pairs], [p[2] for p in pairs]),
                    "gait_v2": best_v2, "gait_new": best_new, "gait_loss": gait_v2[best_v2] - gait_v2[best_new],
                    "action_regret": max(act_v2.values()) - act_v2[max(act_new, key=act_new.get)]})
    return out


# -- D2 ---------------------------------------------------------------------------
class FreeContextModel(KernelBanditModel):
    """The selector's kernel model over an arbitrary, already scaled context vector."""

    @classmethod
    def build(cls, x: np.ndarray, rows: list[dict], y: np.ndarray) -> "FreeContextModel":
        data = {}
        for gait in GAITS:
            idx = [i for i, r in enumerate(rows) if r["gait"] == gait]
            data[gait] = {"x": x[idx], "a": np.array([rows[i]["_a"] for i in idx]).reshape(-1, 3), "y": y[idx]}
        return cls(data, {})

    def choose(self, x: np.ndarray) -> str:
        best = {}
        for gait in GAITS:
            mean, std = self.predict(x, gait, self._grid_a[gait])
            best[gait] = float(np.max(mean - self.kappa * std))
        return max(best, key=best.get)


def loto(x: np.ndarray, rows: list[dict], y: np.ndarray, groups: list[str]) -> dict:
    """Hold out each group; the gait is judged per terrain by its mean observed reward."""
    errors, agree, loss, n = [], 0, [], 0
    names = np.array([r["terrain"] for r in rows])
    groups = np.array(groups)
    for group in sorted(set(groups)):
        train, test = np.nonzero(groups != group)[0], np.nonzero(groups == group)[0]
        model = FreeContextModel.build(x[train], [rows[i] for i in train], y[train])
        errors += [float(model.predict(x[i], rows[i]["gait"], rows[i]["_a"])[0][0]) - y[i] for i in test]
        for terrain in sorted(set(names[test])):
            idx = [i for i in test if names[i] == terrain]
            means = {g: np.mean([y[i] for i in idx if rows[i]["gait"] == g])
                     for g in GAITS if any(rows[i]["gait"] == g for i in idx)}
            choice = model.choose(np.median(x[idx], axis=0))
            best = max(means, key=means.get)
            n += 1
            agree += int(choice == best)
            loss.append(float(means[best] - means.get(choice, min(means.values()))))
    errors = np.array(errors)
    return {"rmse": float(np.sqrt(np.mean(errors ** 2))), "r2": float(1 - np.sum(errors ** 2) / np.sum((y - y.mean()) ** 2)),
            "agree": agree, "n": n, "loss": float(np.mean(loss))}


def d2(rows: list[dict], seed: int = 0) -> list[dict]:
    rows = [r for r in rows if math.isfinite(r["_v2"]) and _f(r.get("ctx_valid_frac")) >= 0.5
            and all(math.isfinite(_f(r.get(f"ctx_{k}"))) for k in CONTEXT_KEYS)]
    for r in rows:
        r["_a"] = normalise_action({k: _f(r[k]) for k in ("stance_m", "step_m", "speed_frac")})
    y = np.array([r["_v2"] for r in rows])
    camera = np.array([[_f(r[f"ctx_{k}"]) for k in CONTEXT_KEYS] for r in rows])
    camera[:, 1] = np.abs(camera[:, 1])
    camera = camera / CONTEXT_SCALE
    rng = np.random.default_rng(seed)

    # What the body felt on this terrain. The trial's own values are results of the action being
    # scored, so using them would leak the answer: take them from ANOTHER trial on the terrain,
    # as if the robot had walked there just before.
    names = np.array([r["terrain"] for r in rows])
    donors = []
    for i, name in enumerate(names):
        others = np.nonzero((names == name) & (np.arange(len(rows)) != i))[0]
        donors.append(int(rng.choice(others)) if others.size else i)

    def felt(key, scale, source):
        values = np.array([_f(rows[j].get(f"walk_{key}_mean")) for j in source])
        return np.clip(np.nan_to_num(values, nan=float(np.nanmedian(values))) / scale, 0, 1.5)[:, None]

    own = list(range(len(rows)))
    slip, tilt = felt("slip_index", 0.5, donors), felt("tilt_variance", 0.001, donors)
    pitch = np.array([[abs(_f(r["ctx_body_pitch_rad"])) / CONTEXT_SCALE[0]] for r in rows])
    noise = rng.normal(0, 0.15, camera.shape)
    sets = {
        "camera, 4 features (current model)": camera,
        "slope pitch + roughness": camera[:, [0, 2]],
        "slope pitch only": camera[:, [0]],
        "without slope": camera[:, [2, 3]],
        "without roughness and step": camera[:, [0, 1]],
        "body pitch from the IMU only (no camera)": pitch,
        "camera + noise (0.15 of full scale)": camera + noise,
        "camera + tilt_variance felt before": np.hstack((camera, tilt)),
        "camera + slip_index felt before": np.hstack((camera, slip)),
        "camera + both felt before": np.hstack((camera, slip, tilt)),
        "[LEAK, for reference: own slip_index]": np.hstack((camera, felt("slip_index", 0.5, own))),
    }
    mu = [str(r.get("surface_mu")) for r in rows]
    return [dict(loto(x, rows, y, list(names)), name=name, mu=loto(x, rows, y, mu)) for name, x in sets.items()]


def slip_vs_mu(rows: list[dict]) -> list[tuple]:
    """Median (p10-p90) slip_index while walking, per slope and friction: can it tell mu apart?"""
    out = []
    for slope in (0, 15, 30, 35, 40):
        for mu in (0.5, 0.8, 1.0):
            v = [_f(r["walk_slip_index_mean"]) for r in rows if not r["terrain"].startswith("rough")
                 and round(_f(r["slope_deg"])) == slope and _f(r["surface_mu"]) == mu]
            v = [a for a in v if math.isfinite(a)]
            if len(v) >= MIN_TRIALS:
                out.append((slope, mu, len(v), float(np.median(v)), *np.percentile(v, (10, 90))))
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", default="results/ai_collect")
    parser.add_argument("--out", default="results/ai_sim2real")
    args = parser.parse_args(argv)
    os.makedirs(args.out, exist_ok=True)
    rows = load(args.data)
    lines = ["# Sim-to-real checks on logged trials (D1, D2)", "",
             f"- data: `{args.data}`, {len(rows)} trials with a fixed action; nothing new was simulated", "",
             "## D1 - reward from on-board signals vs reward v2", "",
             f"Criterion (plan): Spearman >= {RHO_PASS} within each terrain and the same best gait. "
             "Loss / regret are in v2 reward units, 0 = nothing lost.", "",
             "| reward | terrains | median rho | min rho | rho >= 0.8 | same best gait | mean gait loss | mean action regret |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    result: dict = {"d1": {}, "d2": []}
    for name, score in candidates(rows).items():
        per = compare(rows, score)
        rho = np.array([p["rho"] for p in per])
        result["d1"][name] = per
        lines.append(f"| {name} | {len(per)} | {np.nanmedian(rho):.2f} | {np.nanmin(rho):.2f} | {int(np.sum(rho >= RHO_PASS))} | "
                     f"{sum(p['gait_v2'] == p['gait_new'] for p in per)} | {np.mean([p['gait_loss'] for p in per]):.3f} | "
                     f"{np.mean([p['action_regret'] for p in per]):.3f} |")
    for name in ("+ NESM (latched switches) + distance ratio", "[v2 with NESM replaced by latched switches]"):
        lines += ["", f"### Per terrain: {name}", "", "| terrain | n | rho | best gait v2 | best gait | gait loss | action regret |",
                  "|---|---:|---:|---|---|---:|---:|"]
        lines += [f"| {p['terrain']} | {p['n']} | {p['rho']:.2f} | {p['gait_v2']} | {p['gait_new']} | {p['gait_loss']:.3f} | "
                  f"{p['action_regret']:.3f} |" for p in result["d1"][name]]
    err = np.array([[r[f"_nesm_{k}"] - _f(r["nesm_p5_m"]) for k in ("switch", "plan", "latch")] for r in rows])
    lines += ["", "On-board NESM p5 minus ground truth (mm), median [p10, p90]: " + "; ".join(
        f"{label} {np.nanmedian(err[:, i]) * 1000:+.1f} [{np.nanpercentile(err[:, i], 10) * 1000:+.1f}, "
        f"{np.nanpercentile(err[:, i], 90) * 1000:+.1f}]" for i, label in enumerate(("switches", "planned stance", "latched switches"))), "",
        "## D2 - context features (kernel model, reward v2)", "",
        "Left: one terrain held out. Right: one friction value held out (3 folds).", "",
        "| context | RMSE | R2 | gait agreement | gait loss | RMSE (mu) | agreement (mu) |", "|---|---:|---:|---:|---:|---:|---:|"]
    result["d2"] = d2(rows)
    lines += [f"| {c['name']} | {c['rmse']:.3f} | {c['r2']:.2f} | {c['agree']}/{c['n']} | {c['loss']:.3f} | "
              f"{c['mu']['rmse']:.3f} | {c['mu']['agree']}/{c['mu']['n']} |" for c in result["d2"]]
    result["slip_vs_mu"] = slip_vs_mu(rows)
    lines += ["", "### Does slip_index while walking tell friction apart?", "",
              "| slope | mu | n | median slip_index | p10 - p90 |", "|---:|---:|---:|---:|---|"]
    lines += [f"| {s} | {mu} | {n} | {m:.3f} | {lo:.3f} - {hi:.3f} |" for s, mu, n, m, lo, hi in result["slip_vs_mu"]]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(args.out, "report.md"), "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(os.path.join(args.out, "summary.json"), "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=1, default=float)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
