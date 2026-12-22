"""P5: foothold adaptation (fh) vs the blind planner. Writes results/p5_report.md.

    python3 scripts/p5_report.py                      # rerun 22 Dec 2026: blind2 vs fh2, n 6
    python3 scripts/p5_report.py blind fh p5_report_v1   # first run (20 Dec 2026)

Criteria fixed beforehand (config/p5_foothold.yaml): fh must (1) not be worse on flat ground and the
20 deg ramp (success equal, speed within 5 %), (2) pass more trials on obstacles > 10 mm and over the
25 deg ramp top.
Note: the runner ignored --shard for this plan type (fixed 22 Dec 2026), so each of the 4 slots ran all
72 trials with the same jitter: 4 replays of n 3, not n 12. Success is counted over the 12 runs; the
replays only show how repeatable a trial is.
"""
import glob, sys
import pandas as pd

BLIND, FH, NAME = (sys.argv[1:4] + ["blind2", "fh2", "p5_report"][len(sys.argv[1:4]):])

D = []
for tag, mode in ((BLIND, "blind"), (FH, "fh")):
    for f in sorted(glob.glob(f"results/p5_foothold_{tag}/shard_*/e2_trials.csv")):
        D.append(pd.read_csv(f).assign(mode=mode, replay=f.split("/")[-2]))
d = pd.concat(D, ignore_index=True)
d["ok"] = d.success.astype(str) == "True"
d["fell"] = d.fell.astype(str) == "True"
d["sc"] = d.condition.str.split("_").str[1]
G, SC = ("tripod", "ripple", "wave"), ("flat", "r20", "obst10", "obst20", "obst30", "obst40", "rough40", "top25")
rep = d.pivot_table(index=["mode", "trial"], columns="replay", values="ok", aggfunc="first")
replayed = d.duplicated(["mode", "trial"]).any()
g = d.groupby(["sc", "gait", "mode"]).agg(ok=("ok", "sum"), n=("ok", "size"), spd=("speed_m_s", "mean"),
                                          prog=("progress_m", "mean"), nesm=("nesm_p5_m", "mean"),
                                          tilt=("tilt_max_deg", "mean"), sup=("support_feet_mean", "mean"),
                                          plan=("stance_feet_planned_mean", "mean"), cot=("cot", "mean"))
out = ["# P5: วางเท้าจนแตะพื้น (foothold adaptation) เทียบเดินแบบไม่รับรู้พื้น (gait_fast90)", "",
       (f"{d.trial.nunique()} trial ต่อแบบ × 4 รอบซ้ำ (runner ไม่แบ่ง shard ให้แผนนี้ ทุกช่องจึงรันชุดเดียวกันด้วย jitter เดิม: เป็น n 3 รันซ้ำ 4 รอบ ไม่ใช่ n 12); "
        f"ผลสำเร็จต่างกันระหว่างรอบซ้ำ {int((rep.nunique(axis=1) > 1).sum())} จาก {len(rep)} trial" if replayed else
        f"`{BLIND}` เทียบ `{FH}`: {len(d) // 2} trial ต่อแบบ (n {int(d.groupby(['mode', 'condition']).size().max())} ต่อเงื่อนไข)") + f"; ล้ม {int(d.fell.sum())}",
       "", "เกณฑ์ตั้งล่วงหน้า: (1) พื้นราบและลาด 20° สำเร็จเท่าเดิม ความเร็วต่างไม่เกิน 5 % (2) สิ่งกีดขวาง > 10 mm และสันลาด 25° ผ่านมากขึ้น", "",
       "| พื้น | Gait | สำเร็จ blind | สำเร็จ fh | ความเร็ว blind → fh (mm/s) | ระยะเฉลี่ย blind → fh (m) | NESM p5 blind → fh (mm) | เอียงสูงสุด (°) | เท้ารับน้ำหนัก / ตามแผน | CoT |",
       "|---|---|---|---|---|---|---|---|---|---|"]
for sc in SC:
    for ga in G:
        b, f = g.loc[(sc, ga, "blind")], g.loc[(sc, ga, "fh")]
        out.append(f"| {sc} | {ga} | {int(b.ok)}/{int(b.n)} | {int(f.ok)}/{int(f.n)} | {1000 * b.spd:.0f} → {1000 * f.spd:.0f} ({100 * (f.spd / b.spd - 1):+.0f}%) | "
                   f"{b.prog:.2f} → {f.prog:.2f} | {1000 * b.nesm:.1f} → {1000 * f.nesm:.1f} | {b.tilt:.1f} → {f.tilt:.1f} | "
                   f"{b.sup:.1f} → {f.sup:.1f} / {b.plan:.0f} | {b.cot:.2f} → {f.cot:.2f} |")
# criteria
c1 = []
for sc in ("flat", "r20"):
    for ga in G:
        b, f = g.loc[(sc, ga, "blind")], g.loc[(sc, ga, "fh")]
        if f.ok != b.ok or abs(f.spd / b.spd - 1) > 0.05:
            c1.append(f"{sc} {ga} ({100 * (f.spd / b.spd - 1):+.0f}%)")
hard = ("obst20", "obst30", "obst40", "top25")
nb = int(g.loc[list(hard)].xs("blind", level="mode").ok.sum())
nf = int(g.loc[list(hard)].xs("fh", level="mode").ok.sum())
tot = int(g.loc[list(hard)].xs("fh", level="mode").n.sum())
out += ["", "## ตามเกณฑ์", "",
        f"- (1) ไม่แย่ลงบนพื้นราบ/ลาด 20°: **{'ผ่าน' if not c1 else 'ไม่ผ่าน'}**" + (f" – ช้าลงเกิน 5 %: {', '.join(c1)}" if c1 else ""),
        f"- (2) ผ่านสิ่งกีดขวาง > 10 mm + สันลาด 25° มากขึ้น: **{'ผ่าน' if nf > nb else 'ไม่ผ่าน'}** – {nb} → {nf} จาก {tot} รอบ; แยก Gait: "
        + ", ".join(f"{ga} {int(g.loc[list(hard)].xs((ga, 'blind'), level=('gait', 'mode')).ok.sum())} → {int(g.loc[list(hard)].xs((ga, 'fh'), level=('gait', 'mode')).ok.sum())}" for ga in G)]
open(f"results/{NAME}.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
