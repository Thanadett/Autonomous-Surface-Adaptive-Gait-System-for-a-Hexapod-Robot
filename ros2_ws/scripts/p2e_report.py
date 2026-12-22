"""P2 (e): when to switch the gait at a terrain boundary (blend vs stop-and-switch). Writes results/p2e_report.md.

    python3 scripts/p2e_report.py

Outcomes fixed beforehand (config/p2e_switch.yaml): success first; then the lowest SSM in the 1 m
around the boundary (base x within boundary +- 0.5 m); then the time over the course.
SSM/NESM are recomputed from the logged samples exactly as metrics.evaluate() does for a course
(support = contact or within 2 mm of the last touch-down; no terrain plane).
"""
import glob, math, os
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
from hexapod_kinematics import WholeBodyModel
from hexapod_evaluation.metrics import (TrialSamples, body_quantities, foot_radius_from_urdf, support_mask,
                                        measured_ssm, measured_nesm)

HALF = 0.5
TIMINGS = ("before", "at", "after", "none", "all")
rows = []
for mode in ("blend", "stop"):
    for shard in sorted(glob.glob(f"results/p2e_switch_{mode}/shard_*")):
        xml = open(os.path.join(shard, "e2_robot.urdf"), encoding="utf-8").read()
        model, radius = WholeBodyModel.from_urdf(xml), foot_radius_from_urdf(xml)
        for r in pd.read_csv(os.path.join(shard, "e2_trials.csv")).to_dict("records"):
            s = TrialSamples.load(os.path.join(shard, "samples", r["trial"] + ".npz"))
            centres, _, com = body_quantities(s, model)
            sup = support_mask(s.contact, s.swing_plan, centres, plane=None, foot_radius=radius)
            w = np.abs(s.pos[:, 0] - r["x_boundary_m"]) <= HALF
            ssm = measured_ssm(com[w], centres[w], sup[w])
            nesm = measured_nesm(com[w], centres[w], sup[w], radius)
            ssm, nesm = ssm[np.isfinite(ssm)], nesm[np.isfinite(nesm)]
            rows.append(dict(mode=mode, tr=r["group"], timing=r["speed_label"], ok=str(r["success"]) == "True",
                             fell=str(r["fell"]) == "True", t=r["time_to_goal_s"], progress=r["progress_m"],
                             x_sw=r["x_switch_m"] - r["x_boundary_m"] if r["speed_label"] in TIMINGS[:3] else math.nan,
                             ssm_min=1000 * ssm.min() if ssm.size else math.nan,
                             ssm_p5=1000 * np.percentile(ssm, 5) if ssm.size else math.nan,
                             nesm_p5=1000 * np.percentile(nesm, 5) if nesm.size else math.nan,
                             neg=float(np.mean(ssm <= 0)) if ssm.size else math.nan,
                             slip=r["slip_per_m"], n_win=int(w.sum())))
d = pd.DataFrame(rows)
d.to_csv("results/p2e_window.csv", index=False)

TR = {"flat_rough": "พื้นราบ → ขรุขระ (Tripod → Ripple)", "rough_flat": "ขรุขระ → พื้นราบ (Ripple → Tripod)",
      "flat_up20": "พื้นราบ → ขึ้นลาด 20° (Tripod → Ripple)", "down20_flat": "ลงลาด 20° → พื้นราบ (Ripple → Tripod)"}
out = ["# P2 (จ): จังหวะสลับ Gait ที่รอยต่อพื้น (gait_fast90)", "",
       f"{len(d)} trial (blend {int((d['mode'] == 'blend').sum())}, stop {int((d['mode'] == 'stop').sum())}), ล้ม {int(d.fell.sum())}, ไม่ถึงเป้าหมาย {int((~d.ok).sum())}",
       "", "เกณฑ์ตั้งล่วงหน้า: (1) สำเร็จ (2) SSM ต่ำสุดในช่วง base อยู่ห่างรอยต่อ ≤ 0.5 m (สูงกว่าดีกว่า) (3) เวลาเดินทั้งเส้นทาง",
       "`before`/`at`/`after` = สั่งสลับเมื่อ base อยู่ก่อน/ที่ (เท้าหน้าแตะรอยต่อ)/หลังรอยต่อ; `none` = ใช้ Gait แรกตลอด; `all` = ใช้ Gait ที่สองตลอด",
       "SSM คำนวณซ้ำจาก samples แบบเดียวกับ `metrics.evaluate()` (ไม่มีระนาบพื้น จึงติดลบได้บนพื้นขรุขระ) ค่า p5 ทนต่อ outlier มากกว่า min", ""]
for tr in TR:
    out += [f"## {TR[tr]}", "", "| แบบสลับ | จังหวะ | สลับที่ (m จากรอยต่อ) | สำเร็จ | SSM min (mm) | SSM p5 (mm) | NESM p5 (mm) | SSM ≤ 0 | เวลา (s) |", "|---|---|---|---|---|---|---|---|---|"]
    for mode in ("blend", "stop"):
        for tm in TIMINGS:
            q = d[(d.tr == tr) & (d["mode"] == mode) & (d.timing == tm)]
            out.append(f"| {mode} | {tm} | {q.x_sw.mean():+.2f} | {q.ok.sum()}/{len(q)} | {q.ssm_min.mean():.1f} ± {q.ssm_min.std():.1f} | "
                       f"{q.ssm_p5.mean():.1f} | {q.nesm_p5.mean():.1f} | {100 * q.neg.mean():.0f}% | "
                       f"{q.t.mean():.1f} ± {q.t.std():.1f} |".replace("+nan", "–").replace("nan ± nan", "–"))
    # ranking of the three switch timings + the two fixed gaits, by the pre-set order
    out.append("")
    for mode in ("blend", "stop"):
        q = d[(d.tr == tr) & (d["mode"] == mode)]
        g = q.groupby("timing").agg(ok=("ok", "mean"), ssm=("ssm_min", "mean"), t=("t", "mean"))
        g = g.sort_values(["ok", "ssm", "t"], ascending=[False, False, True])
        best, second = g.index[0], g.index[1]
        p = mannwhitneyu(q[q.timing == best].ssm_min, q[q.timing == second].ssm_min).pvalue
        sw = g.loc[list(TIMINGS[:3])].sort_values(["ok", "ssm", "t"], ascending=[False, False, True])
        p_sw = mannwhitneyu(q[q.timing == sw.index[0]].ssm_min, q[q.timing == sw.index[1]].ssm_min).pvalue
        out.append(f"- {mode}: ลำดับ " + " > ".join(g.index) + f"; อันดับ 1 เทียบ 2 (SSM min) p = {p:.2g}; "
                   f"เฉพาะจังหวะสลับ: {sw.index[0]} ดีที่สุด เทียบ {sw.index[1]} p = {p_sw:.2g}")
    out.append("")

# blend vs stop, same transition and timing
out += ["## blend เทียบ stop (จังหวะ before/at/after รวมกัน)", "", "| รอยต่อ | SSM min blend | SSM min stop | p | เวลา blend | เวลา stop | p |", "|---|---|---|---|---|---|---|"]
for tr in TR:
    a = d[(d.tr == tr) & d.timing.isin(TIMINGS[:3]) & (d["mode"] == "blend")]
    b = d[(d.tr == tr) & d.timing.isin(TIMINGS[:3]) & (d["mode"] == "stop")]
    out.append(f"| {tr} | {a.ssm_min.mean():.1f} | {b.ssm_min.mean():.1f} | {mannwhitneyu(a.ssm_min, b.ssm_min).pvalue:.2g} | "
               f"{a.t.mean():.1f} | {b.t.mean():.1f} | {mannwhitneyu(a.t.dropna(), b.t.dropna()).pvalue:.2g} |")
fail = d[~d.ok]
out += ["", "## trial ที่ไม่สำเร็จ", ""] + [f"- {m} {tr} {tm}: {len(q)} trial, หยุดที่ {q.progress.mean():.2f} m (stall 15 s, ไม่ล้ม)"
                                          for (m, tr, tm), q in fail.groupby(["mode", "tr", "timing"])]
open("results/p2e_report.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
