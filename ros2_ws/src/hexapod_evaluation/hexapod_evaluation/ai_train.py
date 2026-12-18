"""Train the contextual-bandit decision model from logged trials (AI pipeline, 18 Dec 2026).

    ros2 run hexapod_evaluation ai_train --data results/ai_collect --out results/ai_model

Reads every e2_trials.csv under --data (the parallel shards included), keeps the trials
with a fixed (logged) action and a valid start context, recomputes the reward from the
stored components (reward.py; other weights = --weights, no new trials needed) and fits
hexapod_gait_selector.bandit.BanditModel. The same script will train on the real robot's
trials (H3): only the data folder changes.

Checks written to report.md (the ones the data plan asks for, 2026-12-04_ai_data_plan.md):
  * leave-one-terrain-out (LOTO): fit without one terrain, predict its trials - R^2 / RMSE of
    the predicted reward, and whether the gait the model picks for that terrain is the gait
    with the best mean observed reward there (the terrain's trials sample all three gaits)
  * learning curve: LOTO RMSE with 25 / 50 / 75 / 100 % of the training trials (the stop
    rule: < 5 % better from 75 to 100 % = enough data)
  * the final model's choice per training terrain
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import math
import os
import time

import numpy as np

from hexapod_gait_selector.action_space import GAITS
from hexapod_gait_selector.bandit import CONTEXT_KEYS, BanditModel, KernelBanditModel, context_vector
from hexapod_gait_selector.reward import REWARD_VERSION, WEIGHTS, reward_from_row


def load_rows(data: str) -> list[dict]:
    paths = sorted(glob.glob(os.path.join(data, "**", "e2_trials.csv"), recursive=True))
    rows = []
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                row["_source"] = os.path.relpath(path, data)
                rows.append(row)
    return rows


def _f(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def dataset(rows: list[dict], weights: dict, min_valid: float = 0.5):
    keep, dropped = [], {"not_fixed": 0, "context": 0, "reward": 0}
    for row in rows:
        if row.get("policy", "fixed") != "fixed":
            dropped["not_fixed"] += 1
            continue
        features = {k: _f(row.get(f"ctx_{k}")) for k in CONTEXT_KEYS}
        if _f(row.get("ctx_valid_frac")) < min_valid or not all(math.isfinite(v) for v in features.values()):
            dropped["context"] += 1
            continue
        r = reward_from_row(row, weights)
        if not math.isfinite(r):
            dropped["reward"] += 1
            continue
        action = {"gait": row["gait"], "stance_m": _f(row["stance_m"]), "step_m": _f(row["step_m"]),
                  "speed_frac": _f(row["speed_frac"])}
        keep.append({"terrain": row.get("terrain", ""), "features": features, "x": context_vector(features),
                     "action": action, "reward": r, "fell": str(row.get("fell")).lower() == "true"})
    return keep, dropped


def fit(samples: list[dict], args, meta=None):
    if getattr(args, "model", "kernel") == "kernel":
        return KernelBanditModel.fit(np.array([s["x"] for s in samples]), [s["action"] for s in samples],
                                     np.array([s["reward"] for s in samples]), h_context=args.h_context,
                                     h_action=args.h_action, kappa=args.kappa, meta=meta)
    return BanditModel.fit(np.array([s["x"] for s in samples]), [s["action"] for s in samples],
                           np.array([s["reward"] for s in samples]), ridge=args.ridge, n_members=args.members,
                           kappa=args.kappa, seed=args.seed, meta=meta)


def predict(model: BanditModel, sample: dict) -> float:
    from hexapod_gait_selector.action_space import normalise_action
    mean, _ = model.predict(sample["x"], sample["action"]["gait"], np.atleast_2d(normalise_action(sample["action"])))
    return float(mean[0])


def best_observed_gait(samples: list[dict]) -> tuple[str, dict]:
    means = {}
    for gait in GAITS:
        r = [s["reward"] for s in samples if s["action"]["gait"] == gait]
        means[gait] = float(np.mean(r)) if r else -math.inf
    return max(means, key=means.get), means


def loto(samples: list[dict], args, fraction: float = 1.0, rng=None) -> dict:
    terrains = sorted({s["terrain"] for s in samples})
    errors, truth, preds, agree, per = [], [], [], 0, []
    for terrain in terrains:
        train = [s for s in samples if s["terrain"] != terrain]
        test = [s for s in samples if s["terrain"] == terrain]
        if fraction < 1.0:
            idx = rng.choice(len(train), max(10, int(round(fraction * len(train)))), replace=False)
            train = [train[i] for i in idx]
        model = fit(train, args)
        p = [predict(model, s) for s in test]
        preds += p
        truth += [s["reward"] for s in test]
        errors += [pi - s["reward"] for pi, s in zip(p, test)]
        median_features = {k: float(np.median([s["features"][k] for s in test])) for k in CONTEXT_KEYS}
        choice = model.select(median_features)
        best, means = best_observed_gait(test)
        agree += int(choice["gait"] == best)
        per.append({"terrain": terrain, "n": len(test), "model_gait": choice["gait"], "best_observed_gait": best,
                    "observed_mean_by_gait": means, "model_action": choice["action"]})
    truth, preds = np.array(truth), np.array(preds)
    ss_res = float(np.sum((truth - preds) ** 2))
    ss_tot = float(np.sum((truth - truth.mean()) ** 2))
    return {"rmse": float(np.sqrt(np.mean(np.square(errors)))), "r2": 1.0 - ss_res / ss_tot if ss_tot > 0 else math.nan,
            "gait_agreement": agree / len(terrains), "terrains": len(terrains), "per_terrain": per}


def report(samples, dropped, cv, curve, final, args, out) -> str:
    lines = [f"# AI pipeline - bandit training report ({time.strftime('%Y-%m-%d %H:%M')})", "",
             f"- data: `{args.data}`; trials used {len(samples)}; dropped {dropped}",
             f"- reward weights {args.weights_used}; model {args.model}"
             + (f" (h_context {args.h_context}, h_action {args.h_action})" if args.model == "kernel"
                else f" (ridge {args.ridge}, ensemble {args.members})") + f"; kappa {args.kappa}",
             f"- falls in the data: {sum(s['fell'] for s in samples)} / {len(samples)}", "",
             "## Leave-one-terrain-out", "",
             f"Reward prediction on unseen terrains: RMSE {cv['rmse']:.3f}, R² {cv['r2']:.2f}; "
             f"the model's gait = the best observed gait on {cv['gait_agreement']:.0%} of {cv['terrains']} terrains.", "",
             "| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |",
             "|---|---:|---|---|---|---|"]
    for p in cv["per_terrain"]:
        m = p["observed_mean_by_gait"]
        a = p["model_action"]
        lines.append(f"| {p['terrain']} | {p['n']} | {p['model_gait']} | {p['best_observed_gait']} | "
                     + " / ".join(f"{m[g]:+.2f}" if math.isfinite(m[g]) else "-" for g in GAITS)
                     + f" | {a['stance_m'] * 1000:.0f} / {a['step_m'] * 1000:.0f}, {a['speed_frac'] * 100:.0f} |")
    lines += ["", "## Learning curve (LOTO RMSE vs share of the training trials)", "",
              "| share | RMSE | R² | gait agreement |", "|---:|---:|---:|---:|"]
    for share, c in curve:
        lines.append(f"| {share:.0%} | {c['rmse']:.3f} | {c['r2']:.2f} | {c['gait_agreement']:.0%} |")
    if len(curve) >= 2:
        gain = (curve[-2][1]["rmse"] - curve[-1][1]["rmse"]) / curve[-2][1]["rmse"]
        lines += ["", f"75 % -> 100 %: RMSE {gain:+.1%} better "
                      f"({'< 5 %: data sufficient by the stop rule' if gain < 0.05 else '>= 5 %: more data would still help'})."]
    lines += ["", "## Final model (all trials): choice per training terrain", "",
              "| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |",
              "|---|---|---:|---:|---:|---:|---|"]
    for terrain in sorted({s["terrain"] for s in samples}):
        test = [s for s in samples if s["terrain"] == terrain]
        f = {k: float(np.median([s["features"][k] for s in test])) for k in CONTEXT_KEYS}
        c = final.select(f)
        a = c["action"]
        lines.append(f"| {terrain} | {c['gait']} | {a['stance_m'] * 1000:.0f} | {a['step_m'] * 1000:.0f} | "
                     f"{a['speed_frac'] * 100:.0f} | {a['score']:+.3f} | "
                     + " / ".join(f"{p:.2f}" for p in c["probabilities"]) + " |")
    text = "\n".join(lines) + "\n"
    with open(os.path.join(out, "report.md"), "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", default="results/ai_collect")
    parser.add_argument("--out", default="results/ai_model")
    parser.add_argument("--model", choices=("kernel", "ridge"), default="kernel",
                        help="kernel regression (default since 18 Dec 2026) or the earlier quadratic ridge")
    parser.add_argument("--h-context", type=float, default=0.15, help="kernel width over the scaled context")
    parser.add_argument("--h-action", type=float, default=0.3, help="kernel width over the [-1, 1] action")
    parser.add_argument("--ridge", type=float, default=1.0)
    parser.add_argument("--members", type=int, default=20)
    parser.add_argument("--kappa", type=float, default=1.0)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--weights", help="reward weights as JSON, e.g. '{\"speed\": 0.4, \"nesm\": 0.2, \"slip\": 0.2, \"cot\": 0.2}'")
    args = parser.parse_args(argv)
    args.weights_used = json.loads(args.weights) if args.weights else dict(WEIGHTS)
    os.makedirs(args.out, exist_ok=True)

    rows = load_rows(args.data)
    samples, dropped = dataset(rows, args.weights_used)
    if len(samples) < 20:
        print(f"only {len(samples)} usable trials in {args.data} ({dropped}) - not enough to train")
        return 1
    cv = loto(samples, args)
    rng = np.random.default_rng(args.seed)
    curve = [(share, loto(samples, args, share, rng)) for share in (0.25, 0.5, 0.75)] + [(1.0, cv)]
    final = fit(samples, args, meta={"trained": time.strftime("%Y%m%d_%H%M"), "trials": len(samples),
                                     "reward_weights": args.weights_used, "reward_version": REWARD_VERSION, "data": os.path.abspath(args.data)})
    final.save(os.path.join(args.out, "bandit.npz"))
    with open(os.path.join(args.out, "train_summary.json"), "w", encoding="utf-8") as handle:
        json.dump({"loto": cv, "curve": [(s, {k: c[k] for k in ("rmse", "r2", "gait_agreement")}) for s, c in curve],
                   "meta": final.meta, "dropped": dropped}, handle, indent=2, default=float)
    print(report(samples, dropped, cv, curve, final, args, args.out))
    print(f"model -> {os.path.join(args.out, 'bandit.npz')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
