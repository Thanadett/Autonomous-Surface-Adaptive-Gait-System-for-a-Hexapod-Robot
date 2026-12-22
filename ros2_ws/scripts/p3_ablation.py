"""P3: which context features help the decision model? (offline, 20 Dec 2026)

    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml nice python3 scripts/p3_ablation.py --data results/p2_data_fast90 --out results/p3_report.md

Same kernel regression and pessimistic choice as hexapod_gait_selector.bandit, any context columns.
Feature sets
  none      no context at all = the best fixed action (gait + posture + speed), the fair baseline
  terrain   plane fit: slope pitch / |roll|, roughness, step height (the current model)
  +probe    + slip_index, tilt_variance, contact_ratio while walking. They are taken from ANOTHER trial on
            the same terrain (what the robot felt just before deciding), never from the trial being
            predicted: that trial's own values are an outcome of its action and would leak the answer.
  +random   + three random columns: the control, a gain here is chance
Hold-outs   one terrain at a time; one friction value at a time.
Regret      on the held-out terrain, best gait's mean observed reward - mean observed reward of the gait
            the model picks (0 = always the best gait). Intervals: bootstrap over terrains.
Runaway     a trial faster than 1.25x its command slid to the goal: scored like a fall unless --keep-runaway.
"""
import argparse, json, math
import numpy as np
from hexapod_evaluation.ai_train import load_rows
from hexapod_gait_selector.action_space import GAITS, GAIT_CONFIG, candidate_grid, normalise_action
from hexapod_gait_selector.bandit import CONTEXT_KEYS, context_vector
from hexapod_gait_selector.reward import FALL_REWARD, reward_from_row

P = argparse.ArgumentParser()
P.add_argument("--data", required=True); P.add_argument("--out"); P.add_argument("--keep-runaway", action="store_true")
P.add_argument("--probes", type=int, default=5, help="random probe draws averaged"); A = P.parse_args()
PROBE = ("walk_slip_index_mean", "walk_tilt_variance_mean", "walk_contact_ratio_mean")
H_C, H_A, W0, NOISE = 0.15, 0.3, 0.05, 0.1
f = lambda v: float(v) if v not in (None, "", "None") else math.nan

S, drop, runaway = [], 0, 0
for r in load_rows(A.data):
    if r.get("policy", "fixed") != "fixed": continue
    ctx = {k: f(r.get(f"ctx_{k}")) for k in CONTEXT_KEYS}
    R = reward_from_row(r)
    if not (f(r.get("ctx_valid_frac")) >= 0.5) or not all(map(math.isfinite, ctx.values())) or not math.isfinite(R):
        drop += 1; continue
    if not A.keep_runaway and f(r.get("speed_ratio")) > 1.25:
        R = FALL_REWARD; runaway += 1
    sc = json.loads(r["scenario"]) if r.get("scenario") else {}
    S.append(dict(t=r["terrain"], mu=float(sc.get("mu", 0.8)), type=sc.get("type", "flat"), x=context_vector(ctx), g=r["gait"], R=R,
                  a=normalise_action({"gait": r["gait"], "stance_m": f(r["stance_m"]), "step_m": f(r["step_m"]), "speed_frac": f(r["speed_frac"])}),
                  p=[f(r.get(k)) for k in PROBE]))
n = len(S); T = np.array([s["t"] for s in S]); MU = np.array([s["mu"] for s in S]); G = np.array([s["g"] for s in S])
X = np.array([s["x"] for s in S]); AC = np.array([s["a"] for s in S]); Y = np.array([s["R"] for s in S]); PR = np.array([s["p"] for s in S])
has_probe = np.isfinite(PR).all(1)
lo, hi = np.nanpercentile(PR, [5, 95], axis=0); PRS = np.clip((PR - lo) / np.where(hi > lo, hi - lo, 1), 0, 1) * 0.5   # half the weight of a full-range terrain feature
grid = {g: np.array([normalise_action(a) for a in candidate_grid() if a["gait"] == g]) for g in GAITS}

def predict(Z, tr, z, g, acts):
    i = tr & (G == g)
    if not i.any(): return np.full(len(acts), -9.0), np.ones(len(acts))
    w = np.exp(-((acts[:, None] - AC[i][None]) ** 2).sum(2) / (2 * H_A ** 2)) * np.exp(-((Z[i] - z) ** 2).sum(1) / (2 * H_C ** 2))
    y = Y[i]; m0 = y.mean(); sw = w.sum(1) + W0; m = ((w * y).sum(1) + W0 * m0) / sw
    v = ((w * (y - m[:, None]) ** 2).sum(1) + W0 * (m0 - m) ** 2) / sw
    return m, np.sqrt((v + NOISE ** 2) * ((w ** 2).sum(1) + W0 ** 2)) / sw

def contexts(name, rng):
    if name == "none": return np.zeros((n, 1))
    if name == "terrain": return X
    if name == "+random": return np.hstack((X, rng.random((n, 3)) * 0.5))
    Z = np.zeros((n, 3))
    for i in range(n):
        o = np.flatnonzero((T == T[i]) & has_probe & (np.arange(n) != i))
        Z[i] = PRS[rng.choice(o)] if len(o) else np.nanmean(PRS, 0)
    return np.hstack((X, Z))

terrains = sorted(set(T))
obs = {t: {g: Y[(T == t) & (G == g)].mean() for g in GAITS if ((T == t) & (G == g)).any()} for t in terrains}
def run(name, hold, frac=1.0):
    """hold: 'terrain' | 'mu' -> per terrain: regret, gait ok, squared errors"""
    reg = {t: [] for t in terrains}; ok = {t: [] for t in terrains}; se = []; picks = {t: [] for t in terrains}
    for d in range(1 if name in ("none", "terrain") and frac == 1 else A.probes):
        rng = np.random.default_rng(d); Z = contexts(name, rng)
        for t in terrains:
            te = T == t; tr = ~te if hold == "terrain" else MU != MU[te][0]
            if frac < 1: tr = tr & (rng.random(n) < frac)
            z = Z[te].mean(0) if not name.startswith("+") else np.r_[np.median(X[te], 0), Z[te][rng.integers(te.sum())][4:]]
            s = {g: np.max(np.subtract(*predict(Z, tr, z, g, grid[g]))) for g in obs[t]}
            g = max(s, key=s.get); picks[t].append(g)
            reg[t].append(max(obs[t].values()) - obs[t][g]); ok[t].append(g == max(obs[t], key=obs[t].get))
            se += [(predict(Z, tr, Z[i], G[i], AC[i:i+1])[0][0] - Y[i]) ** 2 for i in np.flatnonzero(te)]
    return np.array([np.mean(reg[t]) for t in terrains]), np.mean([np.mean(ok[t]) for t in terrains]), math.sqrt(np.mean(se)), picks

def ci(v):
    b = np.random.default_rng(0).choice(v, (4000, len(v))).mean(1); return np.percentile(b, [2.5, 97.5])
out = [f"# P3: ablation ของ context ({GAIT_CONFIG})", "", f"ข้อมูล `{A.data}`: ใช้ {n} trial, {len(terrains)} พื้น, ตัดออก {drop} (context/reward ไม่ครบ), ไถลเกิน 1.25 เท่าของความเร็วสั่ง {runaway}", ""]
for hold, title in (("terrain", "เว้นทีละพื้น"), ("mu", "เว้นทีละค่า μ")):
    if hold == "mu" and len(set(MU)) < 2: continue
    out += [f"## {title}", "", "| feature | regret (95% CI) | Gait ถูก | RMSE | regret − terrain (95% CI) |", "|---|---|---|---|---|"]
    base = run("terrain", hold)
    for name in ("none", "terrain", "+probe", "+random"):
        r, ok, rmse, _ = base if name == "terrain" else run(name, hold); a, b = ci(r); dr = r - base[0]; da, db = ci(dr)
        out.append(f"| {name} | {r.mean():.3f} ({a:.3f}–{b:.3f}) | {ok:.0%} | {rmse:.3f} | " + ("–" if name == "terrain" else f"{dr.mean():+.3f} ({da:+.3f} ถึง {db:+.3f})") + " |")
    for g in GAITS:
        r = np.array([max(o.values()) - o[g] for o in obs.values() if g in o]); a, b = ci(r)
        out.append(f"| {g} ตายตัว | {r.mean():.3f} ({a:.3f}–{b:.3f}) | {np.mean(r == 0):.0%} | | |")
    out.append("")
    if hold == "terrain": keep = base
out += ["## Learning curve (terrain, เว้นทีละพื้น)", "", "| สัดส่วนข้อมูล | RMSE | regret |", "|---|---|---|"]; c = {}
for fr in (0.25, 0.5, 0.75, 1.0):
    r = keep if fr == 1 else run("terrain", "terrain", fr); c[fr] = r[2]; out.append(f"| {fr:.0%} | {r[2]:.3f} | {r[0].mean():.3f} |")
gain = 1 - c[1.0] / c[.75]; out += ["", f"75→100%: RMSE ดีขึ้น {gain:.1%} ({'ข้อมูลพอตามเกณฑ์ < 5%' if gain < .05 else 'ควรเก็บเพิ่ม'})", "", "## รายพื้น (โมเดล terrain ที่ไม่เคยเห็นพื้นนั้น)", "", "| พื้น | เลือก | ดีที่สุด | R เฉลี่ย T/R/W |", "|---|---|---|---|"]
for t in terrains:
    o = obs[t]; out.append(f"| {t} | {keep[3][t][0]} | {max(o, key=o.get)} | " + " / ".join(f"{o.get(g, math.nan):+.2f}" for g in GAITS) + " |")
text = "\n".join(out) + "\n"; print(text)
if A.out: open(A.out, "w", encoding="utf-8").write(text)
