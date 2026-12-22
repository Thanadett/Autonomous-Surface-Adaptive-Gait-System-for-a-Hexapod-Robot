"""P2 (b): gait map over friction x slope x direction (gait_fast90). Writes results/p2b_report.md.

    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml python3 scripts/p2b_report.py
"""
import glob, math
import numpy as np, pandas as pd
from hexapod_gait_selector.action_space import GAIT_CONFIG
from hexapod_gait_selector.reward import reward_from_row, components_from_row

assert GAIT_CONFIG == "gait_fast90.yaml", "run with HEXAPOD_GAIT_CONFIG=gait_fast90.yaml"
G = ("tripod", "ripple", "wave")
d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("results/p2b_ramps_fast90/shard_*/e2_trials.csv"))], ignore_index=True)
d["reached"] = d.success.astype(str) == "True"
# Downhill a robot that slides to the goal also "succeeds" (up to 44x the commanded speed). Controlled =
# reached the goal at <= 1.25x the command; threshold set after seeing the data (normal walking: <= 1.2).
RUNAWAY = 1.25
d["ok"] = d.reached & (d.speed_ratio <= RUNAWAY)
d["fell"] = d.fell.astype(str) == "True"
d[["dir", "mu", "body"]] = d.group.str.extract(r"_(up|down)_mu(\d+)_b(\d+)_").values
d["mu"] = d.mu.astype(int) / 100
d["body"] = d.body.astype(int)
d["a"] = d.slope_deg.abs()
rows = d.to_dict("records")
d["R"] = [reward_from_row(r) for r in rows]
d = d.join(pd.DataFrame([components_from_row(r) for r in rows]))
out = ["# P2 (ข): แผนที่ Gait บนทางลาด (gait_fast90)", "",
       f"{len(d)} trial, ล้ม {int(d.fell.sum())}, ไม่ถึงเป้าหมาย {int((~d.reached).sum())}, ถึงเป้าหมายแต่ไถลเกิน 1.25 เท่าของความเร็วสั่ง {int((d.reached & ~d.ok).sum())} (นับว่าไม่สำเร็จ); มุมจำกัด = มุมสูงสุดที่สำเร็จ ≥ 2/3 ทุกขั้นจากล่างขึ้นบน", ""]

# 1 limits
cell = d.groupby(["dir", "body", "gait", "mu", "a"]).agg(ok=("ok", "mean"), k=("ok", "sum"), n=("ok", "size")).reset_index()
def limit(q):
    m = math.nan
    for a, k in zip(q.a, q.k):
        if k < 2: break
        m = a
    return m
lim = cell.sort_values("a").groupby(["dir", "body", "gait", "mu"])[["a", "k"]].apply(limit).rename("lim").reset_index()
out += ["## มุมจำกัด (องศา)", "", "| ทิศ | ลำตัว | Gait | " + " | ".join(f"μ {m:.1f}" for m in sorted(d.mu.unique())) + " |", "|" + "---|" * 10]
for (di, b, g), q in lim.groupby(["dir", "body", "gait"]):
    out.append(f"| {di} | {b} | {g} | " + " | ".join(f"{v:g}" for v in q.sort_values("mu").lim) + " |")
out.append("| | | atan μ | " + " | ".join(f"{math.degrees(math.atan(m)):.1f}" for m in sorted(d.mu.unique())) + " |")
lim["gap"] = np.degrees(np.arctan(lim.mu)) - lim.lim
out += ["", "atan μ − มุมจำกัด (เฉลี่ย / ช่วง): " + "; ".join(f"{di} {g} {q.gap.mean():.1f} ({q.gap.min():.1f} ถึง {q.gap.max():.1f})" for (di, g), q in lim.groupby(["dir", "gait"])), ""]

# 2 reward map: conditions where all gaits finished every repetition
good = d[d.ok].merge(cell[cell.ok == 1][["dir", "body", "gait", "mu", "a"]], on=["dir", "body", "gait", "mu", "a"])
m = good.groupby(["dir", "body", "mu", "a", "gait"]).R.mean().unstack("gait").dropna()
out += ["## Gait ที่ได้ reward สูงสุด (เฉพาะเงื่อนไขที่ทั้งสาม Gait สำเร็จครบ)", ""]
for (di, b), q in m.groupby(level=[0, 1]):
    win = q.idxmax(axis=1)
    out += [f"**{di}, ลำตัว {b} mm** – " + ", ".join(f"{g} {int((win == g).sum())}" for g in G) + f" จาก {len(q)}", "",
            "| μ \\ มุม | " + " | ".join(f"{a:g}" for a in sorted({i[3] for i in q.index})) + " |", "|" + "---|" * (1 + len({i[3] for i in q.index}))]
    for mu in sorted({i[2] for i in q.index}):
        line = []
        for a in sorted({i[3] for i in q.index}):
            if (di, b, mu, a) in q.index:
                v = q.loc[(di, b, mu, a)].sort_values(ascending=False)
                line.append(f"{v.index[0][0].upper()} {v.iloc[0]:+.2f} (+{v.iloc[0]-v.iloc[1]:.2f})")
            else: line.append("")
        out.append(f"| {mu:.1f} | " + " | ".join(line) + " |")
    out.append("")
# 3 components by distance to the limit
good["margin"] = np.degrees(np.arctan(good.mu)) - good.a
good["band"] = pd.cut(good.margin, [-5, 5, 10, 20, 60], labels=["<5", "5–10", "10–20", ">20"])
t = good.groupby(["dir", "band", "gait"], observed=True)[["R", "speed_m_s", "nesm_p5_m", "slip_per_m", "cot"]].mean().reset_index()
out += ["## องค์ประกอบ ตามระยะห่างจาก atan μ (องศา)", "", "| ทิศ | atan μ − มุม | Gait | R | เร็ว mm/s | NESM p5 mm | slip/m | CoT |", "|" + "---|" * 8]
for r in t.itertuples():
    out.append(f"| {r.dir} | {r.band} | {r.gait} | {r.R:+.3f} | {r.speed_m_s*1000:.0f} | {r.nesm_p5_m*1000:.1f} | {r.slip_per_m:.2f} | {r.cot:.2f} |")
h = good.groupby(["dir", "gait", "mu", "a", "body"]).R.mean().unstack("body").dropna()
out += ["", "ลำตัว 85 − 110 mm (reward): " + "; ".join(f"{di} {g} {(q[85]-q[110]).mean():+.3f}" for (di, g), q in h.groupby(level=[0, 1]))]
text = "\n".join(out) + "\n"
open("results/p2b_report.md", "w", encoding="utf-8").write(text); print(text)

# 4 does the winner depend on the reward weights?
SETS = {"เท่ากัน": (1, 1, 1, 1), "เร็ว ×2": (2, 1, 1, 1), "NESM ×2": (1, 2, 1, 1), "slip ×2": (1, 1, 2, 1), "CoT ×2": (1, 1, 1, 2), "ไม่มีความเร็ว": (0, 1, 1, 1)}
add = ["", "## ความไวต่อน้ำหนักคะแนน: สัดส่วนเงื่อนไขที่แต่ละ Gait ชนะ (T/R/W)", "", "| น้ำหนัก | ขาขึ้น | ขาลง |", "|---|---|---|"]
for name, w in SETS.items():
    good["Rw"] = (w[0]*good.r_speed + w[1]*good.r_nesm - w[2]*good.r_slip - w[3]*good.r_cot) / sum(w)
    win = good.groupby(["dir", "body", "mu", "a", "gait"]).Rw.mean().unstack("gait").dropna().idxmax(axis=1)
    add.append(f"| {name} | " + " | ".join("/".join(f"{(win.xs(di) == g).mean():.0%}" for g in G) for di in ("up", "down")) + " |")
print("\n".join(add)); open("results/p2b_report.md", "a", encoding="utf-8").write("\n".join(add) + "\n")
