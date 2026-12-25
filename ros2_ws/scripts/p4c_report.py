"""P4c, stopped early by the user (25 Dec 2026): AI chooses the gait only, posture locked at 100/30 mm.
Writes results/p4c_report.md. Camera-starved ai / rule trials are left out (list from drop_starved_trials.py
--dry-run); the same table with every trial is printed as a sensitivity check. Reads only, changes no data.

    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml python3 scripts/p4c_report.py
"""
import re, subprocess, sys
import numpy as np, pandas as pd
from scipy.stats import ttest_ind
from hexapod_gait_selector.action_space import GAIT_CONFIG
from hexapod_gait_selector.reward import reward_from_row

assert GAIT_CONFIG == "gait_fast90.yaml", "run with HEXAPOD_GAIT_CONFIG=gait_fast90.yaml"
F = "results/p4c_course_fast90"
log = subprocess.run([sys.executable, "scripts/drop_starved_trials.py", F, "--dry-run"], capture_output=True, text=True, check=True).stdout
starved = set(re.findall(r"^(\S+): [\d.]+ clouds/10 s <", log, re.M))
d = pd.read_csv(f"{F}/shard_0/e2_trials.csv")
d["R"] = [reward_from_row(r) for r in d.to_dict("records")]
d["ok"], d["fell"] = d.success.astype(str) == "True", d.fell.astype(str) == "True"
d["course"] = d.trial.str.extract(r"course_([A-Z])_")[0]
d["pol"] = d.trial.str.extract(r"course_[A-Z]_(.+)_\d+$")[0]
POL = ("ai", "rule", "fixed_tripod", "fixed_ripple")

def report(q0, title):
    out, won = [f"## {title}", "", "| เส้นทาง | policy | n | สำเร็จ | ล้ม | reward (mean ± sd) | เวลา (s) | สลับ Gait | Gait ที่ใช้ |", "|---|---|---|---|---|---|---|---|---|"], []
    tests = []
    for c, q in q0.groupby("course"):
        for p in POL:
            s = q[q.pol == p]
            if s.empty: continue
            used = ", ".join(f"{k} ×{v}" for k, v in s.gaits_used.dropna().value_counts().items())
            sw = f"{s.gait_switches.mean():.1f}" if p in ("ai", "rule") else "–"
            out.append(f"| {c} | {p} | {len(s)} | {s.ok.sum()}/{len(s)} | {s.fell.sum()} | {s.R.mean():+.3f} ± {s.R.std():.3f} | {s.time_to_goal_s.mean():.1f} | {sw} | {used} |")
        g = {p: q[q.pol == p].R for p in POL}
        best = max(POL[2:], key=lambda p: g[p].mean())
        for other in (best, "rule"):
            a, b = g["ai"], g[other]
            if min(len(a), len(b)) < 2:
                tests.append(f"- {c}: AI เทียบ {other}: n ไม่พอ ({len(a)}, {len(b)})"); continue
            t = ttest_ind(a, b, equal_var=False); lo, hi = t.confidence_interval(0.95)
            win = a.mean() > b.mean() and t.pvalue < 0.05
            tests.append(f"- {c}: AI − {other} = {a.mean() - b.mean():+.3f} (95% CI {lo:+.3f} ถึง {hi:+.3f}, Welch p {t.pvalue:.3g}, n {len(a)}/{len(b)})" + ("" if other == "rule" else f" → **{'ผ่าน' if win else 'ไม่ผ่าน'}**"))
            if other == best: won.append(win)
    return out + [""] + tests + ["", f"เกณฑ์หลักผ่าน {sum(won)}/3 เส้นทาง", ""]

out = ["# P4c: AI เลือกเฉพาะ Gait ล็อกท่า 100/30 mm (gait_fast90) – หยุดก่อนครบแผน", "",
       f"{len(d)}/75 trial; ตัดกล้องไม่ทัน {len(starved)} → ใช้ {(~d.trial.isin(starved)).sum()}; AI ท่าอิสระ 0/15 จึงทดสอบเกณฑ์ของสาเหตุไม่ได้", ""]
out += report(d[~d.trial.isin(starved)], "ผลหลัก (ตัด trial ที่กล้องไม่ทัน)") + report(d, "ตรวจความไว (ทุก trial)")
open("results/p4c_report.md", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
print(d[~d.trial.isin(starved)].groupby(["course", "pol"])[[c for c in d if re.search(r"slip|cot|nesm|speed_m|mean_speed|rtf|velocity", c, re.I) and pd.api.types.is_numeric_dtype(d[c])]].mean().round(3).T.to_string())
print(d.loc[~d.ok | d.fell, ["trial", "R", "fell"]].to_string(), sorted(starved))

# Heading / side drift from the recorded pose (added after the results were seen: exploratory).
rows = []
for r in d.itertuples():
    z = np.load(f"{F}/shard_0/samples/{r.trial}.npz")
    x, y, zz, w = z["quat"].T
    yaw = np.degrees(np.unwrap(np.arctan2(2 * (w * zz + x * y), 1 - 2 * (y * y + zz * zz))))
    rows.append((np.abs(z["pos"][:, 1] - z["pos"][0, 1]).max(), np.abs(yaw - yaw[0]).max()))
d["drift"], d["yaw"] = np.array(rows).T
bad = ~d.ok | d.fell
u = d[~d.trial.isin(starved)]
ex = ["## การเบี่ยงออกข้าง (วิเคราะห์ภายหลัง, เชิงสำรวจ)", "",
      f"- ไม่สำเร็จ/ล้ม {bad.sum()} trial: เบี่ยงข้างสูงสุด {d[bad].drift.min():.2f}–{d[bad].drift.max():.2f} m, หันหัวสูงสุด {d[bad].yaw.min():.0f}–{d[bad].yaw.max():.0f}°",
      f"- สำเร็จ {(~bad).sum()} trial: เบี่ยงข้างมัธยฐาน {d[~bad].drift.median():.2f} m (สูงสุด {d[~bad].drift.max():.2f}), หันหัวมัธยฐาน {d[~bad].yaw.median():.0f}°", "",
      "| เส้นทาง | policy | เบี่ยงข้างสูงสุดเฉลี่ย (m) | หันหัวสูงสุดเฉลี่ย (°) | reward เฉพาะ trial ที่สำเร็จ (n) |", "|---|---|---|---|---|"]
for (c, p), s in u.groupby(["course", "pol"]):
    ex.append(f"| {c} | {p} | {s.drift.mean():.2f} | {s.yaw.mean():.0f} | {s[s.ok].R.mean():+.3f} ({s.ok.sum()}) |")
open("results/p4c_report.md", "a", encoding="utf-8").write("\n" + "\n".join(ex) + "\n")
print("\n".join(ex))
