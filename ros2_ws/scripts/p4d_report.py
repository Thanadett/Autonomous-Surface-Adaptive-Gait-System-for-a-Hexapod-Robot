"""P4d: heading hold off / on, paired (plan and criteria: config/p4d_heading.yaml). Writes results/p4d_report.md.
    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml python3 scripts/p4d_report.py"""
import glob
import numpy as np, pandas as pd
from hexapod_gait_selector.reward import reward_from_row

parts = []
for tag, hold in (("fast90", "off"), ("fast90_hh", "on")):
    for f in sorted(glob.glob(f"results/p4d_heading_{tag}/shard_*/e2_trials.csv")):
        d = pd.read_csv(f); d["hold"] = hold; d["dir"] = f.rsplit("/", 1)[0]; parts.append(d)
d = pd.concat(parts, ignore_index=True)
d["R"] = [reward_from_row(r) for r in d.to_dict("records")]
d["ok"], d["fell"] = d.success.astype(str) == "True", d.fell.astype(str) == "True"
yaw, drift = [], []
for r in d.itertuples():
    z = np.load(f"{r.dir}/samples/{r.trial}.npz"); x, y, k, w = z["quat"].T
    a = np.degrees(np.unwrap(np.arctan2(2 * (w * k + x * y), 1 - 2 * (y * y + k * k))))
    yaw.append(np.abs(a - a[0]).max()); drift.append(np.abs(z["pos"][:, 1] - z["pos"][0, 1]).max())
d["yaw"], d["drift"], d["straight"] = yaw, drift, np.array(yaw) <= 20
d["course"] = d.trial.str.extract(r"course_(\w)_")[0]
out = ["# P4d: heading hold ปิด/เปิด (gait_fast90, เส้นทาง G/H)", "", "| เส้นทาง | Gait | hold | n | สำเร็จ | ล้ม | หันสูงสุดเฉลี่ย (°) | หัน ≤ 20° | เบี่ยงข้างเฉลี่ย (m) | reward | slip/m | เวลา (s) | RTF |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for (c, g, h), s in d.groupby(["course", "gait", "hold"]):
    out.append(f"| {c} | {g} | {h} | {len(s)} | {s.ok.sum()} | {s.fell.sum()} | {s.yaw.mean():.0f} | {s.straight.sum()}/{len(s)} | {s.drift.mean():.2f} | {s.R.mean():+.3f} ± {s.R.std():.3f} | {s.slip_per_m.mean():.2f} | {s.time_to_goal_s.mean():.1f} | {s.rtf.mean():.2f} |")
on, off = d[d.hold == "on"], d[d.hold == "off"]
g = lambda q, n: q[q.gait == n]
dr = g(on, "ripple").R.mean() - g(off, "ripple").R.mean()
checks = [("Tripod สำเร็จ ≥ 8/10", g(on, "tripod").ok.sum() >= 8, f"{g(on,'tripod').ok.sum()}/{len(g(on,'tripod'))} (ปิด {g(off,'tripod').ok.sum()}/{len(g(off,'tripod'))})")]
checks += [(f"{n} หัน ≤ 20° ≥ 9/10", g(on, n).straight.sum() >= 9, f"{g(on,n).straight.sum()}/{len(g(on,n))} (ปิด {g(off,n).straight.sum()}/{len(g(off,n))})") for n in ("tripod", "ripple")]
checks += [("Ripple reward ลดไม่เกิน 0.05", dr >= -0.05, f"{dr:+.3f}")]
out += [""] + [f"- {a}: {v} → **{'ผ่าน' if p else 'ไม่ผ่าน'}**" for a, p, v in checks]
open("results/p4d_report.md", "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
