"""Which training settings help the gait / posture model? (offline, 24 Dec 2026)

    HEXAPOD_GAIT_CONFIG=gait_fast90.yaml python3 scripts/ai_tune.py [--data results/p2_data_fast90]

Unlike p3_ablation.py this scores the whole chosen action (gait + body + step + speed) and tunes with
nested cross-validation, so the settings are never picked on the ground they are scored on.
Folds     = ground families (flat, rough 10-20 / 10-30 / 10-40, ramp by signed angle). Outer: one family
            held out. Inner: every other family held out in turn with the outer one removed as well.
Value     = reward of the chosen action on the held-out family, estimated from that family's own trials of
            the same gait: action-kernel average (EVAL_H) shrunk to the gait's mean there (EVAL_W0).
            An estimate from logged trials, not a new experiment.
Baselines = the best single (gait, action) for the training families, chosen in the same nested way, and
            the P4 nominal posture (100 / 30 mm, 100 %) with each gait.
"""
import argparse, itertools, json, math
import numpy as np
from hexapod_evaluation.ai_train import load_rows
from hexapod_gait_selector.action_space import GAITS, GAIT_CONFIG, candidate_grid, normalise_action
from hexapod_gait_selector.bandit import CONTEXT_KEYS, context_vector
from hexapod_gait_selector.reward import FALL_REWARD, reward_from_row

P = argparse.ArgumentParser(); P.add_argument("--data", default="results/p2_data_fast90")
P.add_argument("--out", default="results/ai_tune_report.md"); P.add_argument("--keep-runaway", action="store_true")
P.add_argument("--jobs", type=int, default=10); P.add_argument("--eval-h", type=float, default=0.35); A = P.parse_args()
assert GAIT_CONFIG == "gait_fast90.yaml"
EVAL_H, EVAL_W0 = A.eval_h, 0.3
f = lambda v: float(v) if v not in (None, "", "None") else math.nan
S = []
for r in load_rows(A.data):
    ctx = {k: f(r.get(f"ctx_{k}")) for k in CONTEXT_KEYS}; R = reward_from_row(r)
    if not f(r.get("ctx_valid_frac")) >= 0.5 or not all(map(math.isfinite, ctx.values())) or not math.isfinite(R): continue
    if not A.keep_runaway and f(r.get("speed_ratio")) > 1.25: R = FALL_REWARD
    t = r["terrain"]
    S.append((t, t.split("_")[0].replace("patch", "flat"), GAITS.index(r["gait"]), context_vector(ctx),
              normalise_action({k: r["gait"] if k == "gait" else f(r[k]) for k in ("gait", "stance_m", "step_m", "speed_frac")}), R))
T = np.array([s[0] for s in S]); F = np.array([s[1] for s in S]); G = np.array([s[2] for s in S])
X = np.array([s[3] for s in S]); AC = np.array([s[4] for s in S]); Y = np.array([s[5] for s in S])
fams = sorted(set(F)); nf = len(fams)
grid = [(GAITS.index(a["gait"]), normalise_action(a)) for a in candidate_grid()]
GG = np.array([g for g, _ in grid]); GA = np.array([a for _, a in grid])
sq = lambda a, b: ((a[:, None] - b[None]) ** 2).sum(2)
D_a = sq(GA, AC); SAME = GG[:, None] == G[None]
Q = [(np.median(X[T == t], 0), fams.index(F[T == t][0])) for t in sorted(set(T))]      # one decision per terrain
Q = [q for k in range(nf) for q in [x for x in Q if x[1] == k][:4]]
QX = np.array([q[0] for q in Q]); QF = np.array([q[1] for q in Q]); D_c = sq(QX, X)

# held-out value of every grid action per family
V = np.zeros((nf, len(GG)))
for k, fam in enumerate(fams):
    w = np.exp(-D_a / (2 * EVAL_H ** 2)) * SAME * (F == fam)
    m = np.array([Y[(F == fam) & (G == g)].mean() if ((F == fam) & (G == g)).any() else np.nan for g in range(3)])
    V[k] = (w @ Y + EVAL_W0 * m[GG]) / (w.sum(1) + EVAL_W0)
BEST = np.nanmax(V, 1)

def kernel(tr, qx, dc, hc, ha, kappa):
    """bandit.KernelBanditModel.predict (hierarchical prior), all gaits at once -> score (q, grid)"""
    out = np.full((len(qx), len(GG)), -9.0)
    Wa = np.exp(-D_a[:, tr] / (2 * ha ** 2)); Wc = np.exp(-dc[:, tr] / (2 * hc ** 2)); w0 = 0.05
    for g in range(3):
        i = G[tr] == g; y = Y[tr][i]; rows = GG == g; wa = Wa[rows][:, i]; g0, s0 = y.mean(), y.var()
        for q in range(len(qx)):
            wc = Wc[q, i]; cw = wc.sum() + w0; py = (wc @ y + w0 * g0) / cw
            pv = (wc @ (y - py) ** 2 + w0 * (s0 + (g0 - py) ** 2)) / cw
            w = wa * wc; sw = w.sum(1) + w0; m = (w @ y + w0 * py) / sw
            v = (w @ y ** 2 - 2 * m * (w @ y) + m ** 2 * w.sum(1) + w0 * (pv + (py - m) ** 2)) / sw
            tie = (wa @ y + w0 * g0) / (wa.sum(1) + w0)
            out[q, rows] = m - kappa * np.sqrt((np.maximum(v, 0) + 0.01) * ((w ** 2).sum(1) + w0 ** 2)) / sw + 0.01 * tie
    return out

def gp(tr, qx, dc, lc, la, rho, kappas):
    """GP: context RBF x action RBF x gait correlation rho, + a context-only and a gait term -> {kappa: score}"""
    i = np.flatnonzero(tr); y = Y[i]; mu = y.mean(); sv = y.var(); noise = 0.02
    def k(kc, ka, gk): return sv * (gk * ((0.4 * kc + 0.15) * ka + 0.3 * kc) + 0.15 * kc)
    K = k(np.exp(-DXX[np.ix_(i, i)] / (2 * lc ** 2)), KAA[la][np.ix_(i, i)], np.where(G[i][:, None] == G[i][None], 1.0, rho)) + noise * np.eye(len(i))
    Li = np.linalg.inv(np.linalg.cholesky(K)); al = Li.T @ (Li @ (y - mu)); Lf = Li.T.astype(np.float32)
    res = {q: np.zeros((len(qx), len(GG))) for q in kappas}; ka, gk = KGA[la][:, i], np.where(SAME[:, i], 1.0, rho)
    for q in range(len(qx)):
        ks = k(np.exp(-dc[q, i] / (2 * lc ** 2))[None], ka, gk); m = mu + ks @ al
        sd = np.sqrt(np.maximum(sv - ((ks.astype(np.float32) @ Lf) ** 2).sum(1), 1e-9))
        for kap in kappas: res[kap][q] = m - kap * sd
    return res
DXX, DAA = sq(X, X), sq(AC, AC)
KAA = {la: np.exp(-DAA / (2 * la ** 2)) for la in (0.5, 1.0, 2.0)}; KGA = {la: np.exp(-D_a / (2 * la ** 2)) for la in (0.5, 1.0, 2.0)}

def ridge(tr, qx, lam):
    """one quadratic per gait (the first model), no ensemble"""
    def D(c, a):
        z = np.hstack((c, a)); iu = np.triu_indices(z.shape[1]); return np.hstack((np.ones((len(z), 1)), z, (z[:, :, None] * z[:, None])[:, iu[0], iu[1]]))
    out = np.zeros((len(qx), len(GG)))
    for g in range(3):
        i = tr & (G == g); M = D(X[i], AC[i]); pen = lam * np.eye(M.shape[1]); pen[0, 0] = 0
        w = np.linalg.solve(M.T @ M + pen, M.T @ Y[i]); rows = GG == g
        for q in range(len(qx)): out[q, rows] = D(np.repeat(qx[q:q + 1], rows.sum(), 0), GA[rows]) @ w
    return out

def fixed(tr, h):
    w = np.exp(-D_a[:, tr] / (2 * h ** 2)) * SAME[:, tr]
    fw = np.array([1.0 / (F[tr] == x).sum() for x in F[tr]])       # every family counts the same
    w = w * fw; m = np.array([np.average(Y[tr][G[tr] == g], weights=fw[G[tr] == g]) for g in range(3)])
    return (w @ Y[tr] + 0.01 * m[GG]) / (w.sum(1) + 0.01)

KAP = (0.0, 0.5, 1.0, 2.0)
CONF = {"kernel": [("kernel", hc, ha, k) for hc in (0.05, 0.08, 0.15, 0.3, 0.6) for ha in (0.2, 0.3, 0.5, 0.8) for k in KAP],
        "gp": [("gp", lc, la, rho, k) for lc in (0.1, 0.2, 0.4, 0.8) for la in (0.5, 1.0, 2.0) for rho in (0.0, 0.5, 0.8) for k in KAP],
        "ridge": [("ridge", l) for l in (0.1, 1.0, 10.0, 100.0)],
        "best_fixed": [("fixed", h) for h in (0.2, 0.35, 0.5)]}
ALL = [c for v in CONF.values() for c in v]

def choices(tr, qi):
    """config -> chosen grid index per query"""
    qx, dc = QX[qi], D_c[qi]; res = {}
    for _, hc, ha, k in CONF["kernel"]: res[("kernel", hc, ha, k)] = kernel(tr, qx, dc, hc, ha, k).argmax(1)
    for lc, la, rho in itertools.product((0.1, 0.2, 0.4, 0.8), (0.5, 1.0, 2.0), (0.0, 0.5, 0.8)):
        for k, s in gp(tr, qx, dc, lc, la, rho, KAP).items(): res[("gp", lc, la, rho, k)] = s.argmax(1)
    for (_, l) in CONF["ridge"]: res[("ridge", l)] = ridge(tr, qx, l).argmax(1)
    for (_, h) in CONF["best_fixed"]: res[("fixed", h)] = np.full(len(qi), int(fixed(tr, h).argmax()))
    return res

def job(ab):
    a, b = ab                                                      # train without a and b, score both (one fit)
    qi = np.flatnonzero((QF == a) | (QF == b)); res = choices((F != fams[a]) & (F != fams[b]), qi)
    v = [{c: float(np.mean(V[k, idx[QF[qi] == k]])) for c, idx in res.items()} for k in (a, b)]
    return ab, v[0], (v[1] if b != a else None)

if __name__ == "__main__":
    import multiprocessing as mp
    print(len(Y), "trials;", nf, "families;", len(ALL), "settings", flush=True)
    pairs = [(a, b) for a in range(nf) for b in range(a, nf)]; outer, inner = {}, {}
    with mp.Pool(A.jobs) as pool:
        for done, ((a, b), va, vb) in enumerate(pool.imap_unordered(job, pairs), 1):
            if done % 15 == 0: print(f"{done}/{len(pairs)} pairs", flush=True)
            if a == b: outer[a] = va
            else: inner[(a, b)] = va; inner[(b, a)] = vb          # inner[(scored, removed)]
    reg = lambda v, k: BEST[k] - v
    rows, picked = {}, {}
    for name, confs in {**CONF, "any": ALL}.items():
        r = []
        for k in range(nf):
            sc = {c: np.mean([reg(inner[(j, k)][c], j) for j in range(nf) if j != k]) for c in confs}
            c = min(sc, key=sc.get); picked.setdefault(name, []).append(c); r.append(reg(outer[k][c], k))
        rows[f"{name} (nested)"] = np.array(r)
    rows["โมเดลปัจจุบัน h_c 0.08 h_a 0.3 κ 1"] = np.array([reg(outer[k][("kernel", 0.08, 0.3, 1.0)], k) for k in range(nf)])
    nom = normalise_action({"gait": "tripod", "stance_m": 0.10, "step_m": 0.030, "speed_frac": 1.0})
    for g in range(3):
        i = np.flatnonzero(GG == g)[((GA[GG == g] - nom) ** 2).sum(1).argmin()]; rows[f"{GAITS[g]} ตายตัว ~100/30 mm 100 %"] = reg(V[:, i], np.arange(nf))
    # one tuned posture per gait but the right gait each time = what gait choice alone can win
    gb = np.array([[V[k][GG == g].max() for g in range(3)] for k in range(nf)])
    base = rows["best_fixed (nested)"]; rng = np.random.default_rng(0)
    def ci(v): return np.percentile(rng.choice(v, (4000, len(v))).mean(1), [2.5, 97.5])
    out = ["# ปรับค่าการฝึกโมเดล AI (offline, 24 ธ.ค. 2569)", "", f"{len(Y)} trial, {nf} กลุ่มพื้น, {len(ALL)} ชุดค่า; nested CV เว้นทั้งกลุ่มพื้น; regret = ค่าประมาณ reward ของ action ที่ดีที่สุดบนพื้นนั้น − ของ action ที่เลือก (ต่ำ = ดี)", "",
           "| วิธี | regret (95% CI) | ต่างจาก action ตายตัวที่ดีที่สุด (95% CI) | แย่ที่สุด |", "|---|---|---|---|"]
    for n, r in sorted(rows.items(), key=lambda kv: kv[1].mean()):
        a, b = ci(r); d = r - base; da, db = ci(d)
        out.append(f"| {n} | {r.mean():.3f} ({a:.3f}–{b:.3f}) | {d.mean():+.3f} ({da:+.3f} ถึง {db:+.3f}) | {fams[int(r.argmax())]} {r.max():.2f} |")
    out += ["", "## ค่าที่ nested CV เลือก (จำนวนครั้ง)", ""]
    for n, c in picked.items():
        u = {}; [u.__setitem__(x, u.get(x, 0) + 1) for x in c]; out.append(f"- {n}: " + ", ".join(f"{k} ×{v}" for k, v in sorted(u.items(), key=lambda kv: -kv[1])[:4]))
    out += ["", "## รายกลุ่มพื้น", "", "| พื้น | trial | เพดาน T/R/W | regret: " + " / ".join(("ปัจจุบัน", "kernel", "gp", "ตายตัวที่ดีที่สุด")) + " |", "|---|---|---|---|"]
    for k in range(nf):
        out.append(f"| {fams[k]} | {(F == fams[k]).sum()} | " + " / ".join(f"{x:+.2f}" for x in gb[k]) + " | " + " / ".join(f"{rows[n][k]:.2f}" for n in ("โมเดลปัจจุบัน h_c 0.08 h_a 0.3 κ 1", "kernel (nested)", "gp (nested)", "best_fixed (nested)")) + " |")
    out += ["", "## ผลของแต่ละค่า (regret เฉลี่ย เว้นกลุ่มพื้น, ค่าอื่นดีที่สุด; ดูแนวโน้มเท่านั้น)", ""]
    m = {c: np.mean([reg(outer[k][c], k) for k in range(nf)]) for c in ALL}
    for n, names in (("kernel", ("h_c", "h_a", "κ")), ("gp", ("l_c", "l_a", "ρ", "κ"))):
        for j, nm in enumerate(names, 1):
            vals = sorted({c[j] for c in CONF[n]}); out.append(f"- {n} {nm}: " + ", ".join(f"{v:g} → {min(m[c] for c in CONF[n] if c[j] == v):.3f}" for v in vals))
    fx = GG[int(fixed(np.ones(len(Y), bool), 0.35).argmax())], candidate_grid()[int(fixed(np.ones(len(Y), bool), 0.35).argmax())]
    out += ["", f"action ตายตัวที่ดีที่สุดจากข้อมูลทั้งหมด: {fx[1]}"]
    text = "\n".join(out) + "\n"; print(text); open(A.out, "w", encoding="utf-8").write(text)
