"""P4: AI selector on unseen mixed-terrain courses (config/p4_course.yaml). Writes results/p4_report.md
(results/p4b_report.md for a p4b_* folder).

    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml python3 scripts/p4_report.py [results/p4_course_fast90]

Criterion fixed before the runs: per course, AI's mean reward v2 higher than the best fixed gait's on that
course, Welch t-test p < 0.05. Secondary: AI vs rule, success / falls, gaits used.
"""
import glob, math, sys
import numpy as np, pandas as pd
from scipy.stats import ttest_ind
from hexapod_gait_selector.action_space import GAIT_CONFIG
from hexapod_gait_selector.reward import reward_from_row

assert GAIT_CONFIG == "gait_fast90.yaml", "run with HEXAPOD_GAIT_CONFIG=gait_fast90.yaml"
folder = sys.argv[1] if len(sys.argv) > 1 else "results/p4_course_fast90"
name = "p4b" if "p4b_" in folder else "p4"
d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{folder}/shard_*/e2_trials.csv"))], ignore_index=True)
d["R"] = [reward_from_row(r) for r in d.to_dict("records")]
d["ok"] = d.success.astype(str) == "True"
d["fell"] = d.fell.astype(str) == "True"
d["course"] = d.trial.str.extract(r"course_([A-Z])_")[0]
d["pol"] = d.trial.str.extract(r"course_[A-Z]_(.+)_\d+$")[0]
POL = ("ai", "rule", "fixed_tripod", "fixed_ripple", "fixed_wave")
out = [f"# {name.upper().replace('B', 'b')}: AI บนเส้นทางที่ไม่เคยเห็น (gait_fast90)", "",
       f"{len(d)} trial, ล้ม {int(d.fell.sum())}; reward v2 คำนวณซ้ำด้วย `reward_from_row`; "
       f"reward ที่ runner บันทึกต่างจากที่คำนวณซ้ำสูงสุด {np.nanmax(np.abs(d.R - d.reward)):.3g}", ""]
verdict = []
for c, q in d.groupby("course"):
    out += [f"## เส้นทาง {c}", "", "| policy | n | สำเร็จ | ล้ม | reward (mean ± sd) | เวลา (s) | Gait ที่ใช้ (AI/rule) | สลับ Gait |", "|---|---|---|---|---|---|---|---|"]
    for p in POL:
        s = q[q.pol == p]
        if s.empty: continue
        used = s.gaits_used.dropna().value_counts().head(3)
        out.append(f"| {p} | {len(s)} | {s.ok.sum()}/{len(s)} | {s.fell.sum()} | {s.R.mean():+.3f} ± {s.R.std():.3f} | "
                   f"{s.time_to_goal_s.mean():.1f} | " + ", ".join(f"{k} ×{v}" for k, v in used.items()) +
                   f" | {s.gait_switches.mean():.1f} |".replace("nan", "–"))
    fixed = {p: q[q.pol == p].R for p in POL if p.startswith("fixed_") and (q.pol == p).any()}
    best = max(fixed, key=lambda p: fixed[p].mean())
    ai, rule = q[q.pol == "ai"].R, q[q.pol == "rule"].R
    t = ttest_ind(ai, fixed[best], equal_var=False)
    tr = ttest_ind(ai, rule, equal_var=False)
    win = ai.mean() > fixed[best].mean() and t.pvalue < 0.05
    verdict.append((c, win))
    out += ["", f"- **เกณฑ์หลัก:** AI {ai.mean():+.3f} เทียบ Gait ตายตัวที่ดีที่สุด ({best}) {fixed[best].mean():+.3f}: "
            f"ต่าง {ai.mean() - fixed[best].mean():+.3f}, Welch p = {t.pvalue:.3g} → **{'ผ่าน' if win else 'ไม่ผ่าน'}**",
            f"- AI เทียบ rule: ต่าง {ai.mean() - rule.mean():+.3f}, p = {tr.pvalue:.3g}", ""]
out += ["## สรุป", "", "เกณฑ์หลักผ่าน " + f"{sum(w for _, w in verdict)}/{len(verdict)} เส้นทาง (" +
        ", ".join(f"{c} {'ผ่าน' if w else 'ไม่ผ่าน'}" for c, w in verdict) + ")"]
open(f"results/{name}_report.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
