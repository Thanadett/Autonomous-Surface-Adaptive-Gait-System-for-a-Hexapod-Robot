# AI pipeline - bandit training report (2026-12-18 16:40)

- data: `results/ai_collect`; trials used 209; dropped {'not_fixed': 0, 'context': 11, 'reward': 0}
- reward weights {'speed': 0.3333333333333333, 'ssm': 0.3333333333333333, 'cot': 0.3333333333333333}; ridge 5.0; ensemble 20; kappa 2.0
- falls in the data: 5 / 209

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.403, R² -0.03; the model's gait = the best observed gait on 73% of 15 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.5 | 10 | tripod | tripod | +0.36 / +0.32 / +0.28 | 115 / 20, 100 |
| patch_mu0.8 | 46 | tripod | tripod | +0.32 / +0.27 / +0.22 | 135 / 25, 90 |
| patch_mu1 | 10 | tripod | tripod | +0.32 / +0.26 / +0.21 | 135 / 30, 90 |
| ramp15_mu0.5 | 10 | tripod | tripod | +0.32 / +0.28 / +0.24 | 135 / 20, 100 |
| ramp15_mu0.8 | 10 | tripod | ripple | +0.24 / +0.27 / +0.20 | 135 / 20, 100 |
| ramp15_mu1 | 10 | tripod | tripod | +0.25 / +0.21 / +0.18 | 135 / 20, 100 |
| ramp30_mu0.5 | 10 | tripod | ripple | -0.80 / -0.48 / -0.52 | 135 / 20, 70 |
| ramp30_mu0.8 | 10 | tripod | tripod | +0.16 / +0.14 / +0.09 | 135 / 15, 100 |
| ramp30_mu1 | 10 | tripod | ripple | +0.12 / +0.12 / +0.09 | 135 / 15, 90 |
| ramp35_mu0.8 | 10 | tripod | tripod | +0.14 / +0.05 / +0.05 | 135 / 20, 90 |
| ramp35_mu1 | 10 | tripod | tripod | +0.12 / +0.07 / +0.03 | 135 / 20, 70 |
| ramp40_mu1 | 10 | tripod | ripple | +0.05 / +0.05 / -0.05 | 135 / 20, 80 |
| ramp45_mu1 | 5 | tripod | tripod | -1.50 / -1.50 / -1.50 | 135 / 15, 100 |
| rough10-30_s21 | 24 | tripod | tripod | -0.22 / -0.40 / -0.63 | 135 / 20, 100 |
| rough10-30_s22 | 24 | tripod | tripod | -0.12 / -0.34 / -0.65 | 135 / 25, 80 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.453 | -0.29 | 53% |
| 50% | 0.447 | -0.26 | 47% |
| 75% | 0.415 | -0.08 | 60% |
| 100% | 0.403 | -0.03 | 73% |

75 % -> 100 %: RMSE +2.7% better (< 5 %: data sufficient by the stop rule).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.5 | tripod | 135 | 30 | 90 | +0.285 | 0.89 / 0.11 / 0.00 |
| patch_mu0.8 | tripod | 135 | 30 | 90 | +0.284 | 0.89 / 0.11 / 0.00 |
| patch_mu1 | tripod | 135 | 30 | 90 | +0.285 | 0.89 / 0.11 / 0.00 |
| ramp15_mu0.5 | tripod | 135 | 25 | 80 | +0.250 | 0.88 / 0.12 / 0.00 |
| ramp15_mu0.8 | tripod | 135 | 25 | 80 | +0.249 | 0.88 / 0.12 / 0.00 |
| ramp15_mu1 | tripod | 135 | 25 | 80 | +0.252 | 0.88 / 0.12 / 0.00 |
| ramp30_mu0.5 | tripod | 135 | 20 | 70 | +0.160 | 0.92 / 0.08 / 0.00 |
| ramp30_mu0.8 | tripod | 135 | 20 | 70 | +0.175 | 0.91 / 0.08 / 0.01 |
| ramp30_mu1 | tripod | 135 | 20 | 70 | +0.175 | 0.91 / 0.08 / 0.01 |
| ramp35_mu0.8 | tripod | 135 | 15 | 70 | +0.133 | 0.90 / 0.09 / 0.01 |
| ramp35_mu1 | tripod | 135 | 15 | 70 | +0.134 | 0.90 / 0.09 / 0.01 |
| ramp40_mu1 | tripod | 135 | 15 | 70 | +0.088 | 0.90 / 0.09 / 0.01 |
| ramp45_mu1 | tripod | 135 | 15 | 70 | +0.006 | 0.91 / 0.08 / 0.01 |
| rough10-30_s21 | tripod | 135 | 30 | 90 | +0.164 | 0.88 / 0.11 / 0.00 |
| rough10-30_s22 | tripod | 135 | 30 | 90 | +0.193 | 0.89 / 0.11 / 0.00 |
