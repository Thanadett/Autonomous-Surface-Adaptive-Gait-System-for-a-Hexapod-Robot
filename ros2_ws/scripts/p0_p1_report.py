#!/usr/bin/env python3
"""P0 / P1 report: results/p1_sens_* (scripts/run_p0_p1.sh) -> results/p0_p1_report.md

Criteria, written 19 Dec 2026 before the results were seen:
 P0  same as base: success counts equal in every cell, mean speed within 2 %, SSM min within 3 mm
     (cells = gait x terrain, n = 3). hw_v2_est is only described: it is a different robot.
 P1  conclusions checked per variant:
   C1 Tripod is the fastest gait on flat ground and nobody falls there
   C2 friction sets the limit: 35 deg is climbed (>= 2/3) when atan(mu) > 35 deg, by every gait, and
      not when atan(mu) <= 35 deg
   C3 a gait other than Tripod has the best reward on the 35 deg ramp (reward v2; V_REF = 0.144 m/s
      here, the top speed of gait_fast90, because v2's 0.10 clips it)
   C4 order of the SSM minimum on the 35 deg ramp: Wave > Ripple > Tripod
"""
import glob
import math
import os
import sys

import pandas as pd

sys.path[:0] = ["src/hexapod_gait_selector"]
from hexapod_gait_selector import reward as rw  # noqa: E402

rw.V_REF = 0.144
frames = []
for path in sorted(glob.glob("results/p1_sens_*/e2_trials.csv")):
    folder = os.path.basename(os.path.dirname(path))
    if not os.path.exists(os.path.join(os.path.dirname(path), "done")):
        print("unfinished, left out:", folder)
        continue
    d = pd.read_csv(path)
    d["folder"] = folder
    d["variant"] = {"p1_sens_mu_mu": "mu", "p1_sens_hw_v2_est_v2": "hw_v2_est"}.get(folder, folder.replace("p1_sens_", ""))
    frames.append(d)
d = pd.concat(frames, ignore_index=True)
d["mu"] = d.condition.str.extract(r"_mu(\d+)")[0].astype(float) / 100
d["terrain"] = d.condition.str.extract(r"_(flat|r20|r35)_")[0]
d.loc[d.variant == "mu", "variant"] = d.mu.map({0.7: "mu0.7", 0.9: "mu0.9"})
d["ok"] = d.success.astype(str) == "True"
d["fell"] = d.fell.astype(str) == "True"
# Slip repaired after the fact (scripts/slip_check.py): the recorder marked swinging feet as standing
# when several simulations ran at once. Success, speed and the SSM minimum are unaffected.
fixed = pd.read_csv("results/p1_slip_fixed.csv").set_index(["folder", "trial"])
keys = list(zip(d.folder, d.trial))
d["slip_raw"] = d.slip_mean_m
for col in ("slip_mean_m", "slip_per_m"):      # slip_per_m is the one in the reward
    d[col] = pd.Series([fixed[col].get(k, float("nan")) for k in keys], index=d.index).fillna(d[col])
print("slip repaired in", int((d.slip_mean_m - d.slip_raw).abs().gt(1e-4).sum()), "trials;",
      int((~pd.Series([k in fixed.index for k in keys])).sum()), "trials not in the repair file")
d["reward"] = [rw.reward_from_row(r) for r in d.to_dict("records")]
cells = d.groupby(["variant", "terrain", "gait"]).agg(
    n=("ok", "size"), ok=("ok", "sum"), fell=("fell", "sum"), v=("speed_m_s", "mean"), ssm=("ssm_min_m", "min"),
    slip=("slip_mean_m", "mean"), cot=("cot", "mean"), reward=("reward", "mean"), mu=("mu", "first"))
base = cells.loc["base"]
out = ["# P0 / P1 (gait_fast90, 19 Dec 2026)", "", __doc__.split("\n\n", 1)[1], "Slip (and so the reward) is the repaired value, see scripts/slip_check.py; the criteria are unchanged.", "", "## P0", "",
       "| variant | success equal | max speed difference | max SSM difference | same as base |", "|---|---|---|---|---|"]
for v in ("repeat", "step0.5ms", "hw_v2_est"):
    if v not in cells.index.get_level_values(0):
        continue
    c = cells.loc[v]
    dv, ds = ((c.v - base.v) / base.v).abs().max() * 100, (c.ssm - base.ssm).abs().max() * 1000
    same = (c.ok == base.ok).all()
    out.append(f"| {v} | {same} | {dv:.1f} % | {ds:.1f} mm | {'yes' if same and dv <= 2 and ds <= 3 else 'NO'} |")
out += ["", "## P1", "", "| variant | C1 | C2 | C3 | C4 | 35 deg ok T/R/W | fastest flat | best reward 35 deg |",
        "|---|---|---|---|---|---|---|---|"]
for v in [x for x in ["base"] + sorted(set(cells.index.get_level_values(0)) - {"base", "repeat", "step0.5ms"})]:
    c = cells.loc[v]
    flat, r35 = c.loc["flat"], c.loc["r35"]
    mu = float(r35.mu.iloc[0])
    climbs = r35.ok >= 2
    expect = math.degrees(math.atan(mu)) > 35.0 + 1e-6
    c1 = flat.v.idxmax() == "tripod" and flat.fell.sum() == 0
    c3 = r35.reward.idxmax() != "tripod"
    c4 = r35.ssm["wave"] > r35.ssm["ripple"] > r35.ssm["tripod"]
    mark = lambda b: "ok" if b else "**NO**"  # noqa: E731
    out.append(f"| {v} | {mark(c1)} | {mark((climbs == expect).all())} | {mark(c3) if climbs.any() else 'n/a'} | "
               f"{mark(c4) if climbs.any() else 'n/a'} | {r35.ok['tripod']}/{r35.ok['ripple']}/{r35.ok['wave']} | "
               f"{flat.v.idxmax()} | {r35.reward.idxmax()} |")
out += ["", "## Largest effect per variant (change from base, cells where both climbed)", "",
        "| variant | speed % | SSM mm | slip mm | CoT | success changes |", "|---|---|---|---|---|---|"]
for v in sorted(set(cells.index.get_level_values(0)) - {"base"}):
    c = cells.loc[v]
    both = (c.ok >= 2) & (base.ok >= 2)
    big = lambda s: s[both].loc[s[both].abs().idxmax()]  # noqa: E731
    changed = [f"{t}/{g} {base.ok[t, g]}->{c.ok[t, g]}" for t, g in c.index if c.ok[t, g] != base.ok[t, g]]
    out.append(f"| {v} | {big((c.v / base.v - 1) * 100):+.1f} | {big((c.ssm - base.ssm) * 1000):+.1f} | "
               f"{big((c.slip - base.slip) * 1000):+.1f} | {big(c['cot'] - base['cot']):+.2f} | {', '.join(changed) or '-'} |")
table = cells.copy()
table[["v", "ssm", "slip"]] *= 1000
out += ["", "## Cells", "", "```", table.round(2).to_string(), "```", ""]
open("results/p0_p1_report.md", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
