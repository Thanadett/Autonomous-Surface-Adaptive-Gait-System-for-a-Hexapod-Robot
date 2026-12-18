# AI pipeline - bandit training report (2026-12-18 16:39)

- data: `results/ai_collect`; trials used 209; dropped {'not_fixed': 0, 'context': 11, 'reward': 0}
- reward weights {'speed': 0.3333333333333333, 'ssm': 0.3333333333333333, 'cot': 0.3333333333333333}; ridge 1.0; ensemble 20; kappa 1.0
- falls in the data: 5 / 209

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.347, R² 0.24; the model's gait = the best observed gait on 27% of 15 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.5 | 10 | ripple | tripod | +0.36 / +0.32 / +0.28 | 135 / 25, 100 |
| patch_mu0.8 | 46 | ripple | tripod | +0.32 / +0.27 / +0.22 | 135 / 20, 100 |
| patch_mu1 | 10 | ripple | tripod | +0.32 / +0.26 / +0.21 | 135 / 20, 100 |
| ramp15_mu0.5 | 10 | ripple | tripod | +0.32 / +0.28 / +0.24 | 135 / 20, 100 |
| ramp15_mu0.8 | 10 | tripod | ripple | +0.24 / +0.27 / +0.20 | 135 / 20, 100 |
| ramp15_mu1 | 10 | tripod | tripod | +0.25 / +0.21 / +0.18 | 125 / 15, 100 |
| ramp30_mu0.5 | 10 | tripod | ripple | -0.80 / -0.48 / -0.52 | 125 / 15, 100 |
| ramp30_mu0.8 | 10 | tripod | tripod | +0.16 / +0.14 / +0.09 | 135 / 15, 100 |
| ramp30_mu1 | 10 | tripod | ripple | +0.12 / +0.12 / +0.09 | 135 / 15, 100 |
| ramp35_mu0.8 | 10 | tripod | tripod | +0.14 / +0.05 / +0.05 | 135 / 20, 100 |
| ramp35_mu1 | 10 | ripple | tripod | +0.12 / +0.07 / +0.03 | 135 / 30, 100 |
| ramp40_mu1 | 10 | tripod | ripple | +0.05 / +0.05 / -0.05 | 135 / 15, 100 |
| ramp45_mu1 | 5 | tripod | tripod | -1.50 / -1.50 / -1.50 | 135 / 15, 100 |
| rough10-30_s21 | 24 | ripple | tripod | -0.22 / -0.40 / -0.63 | 135 / 20, 100 |
| rough10-30_s22 | 24 | ripple | tripod | -0.12 / -0.34 / -0.65 | 135 / 20, 100 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.465 | -0.36 | 73% |
| 50% | 0.431 | -0.17 | 47% |
| 75% | 0.369 | 0.14 | 40% |
| 100% | 0.347 | 0.24 | 27% |

75 % -> 100 %: RMSE +6.1% better (>= 5 %: more data would still help).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.5 | ripple | 135 | 25 | 100 | +0.415 | 0.35 / 0.65 / 0.01 |
| patch_mu0.8 | ripple | 135 | 25 | 100 | +0.413 | 0.34 / 0.65 / 0.01 |
| patch_mu1 | ripple | 135 | 25 | 100 | +0.414 | 0.34 / 0.65 / 0.01 |
| ramp15_mu0.5 | tripod | 135 | 20 | 100 | +0.393 | 0.71 / 0.29 / 0.00 |
| ramp15_mu0.8 | tripod | 135 | 20 | 100 | +0.390 | 0.71 / 0.29 / 0.00 |
| ramp15_mu1 | tripod | 135 | 20 | 100 | +0.397 | 0.71 / 0.29 / 0.00 |
| ramp30_mu0.5 | tripod | 135 | 15 | 100 | +0.305 | 0.97 / 0.03 / 0.00 |
| ramp30_mu0.8 | tripod | 135 | 15 | 100 | +0.347 | 0.97 / 0.03 / 0.00 |
| ramp30_mu1 | tripod | 135 | 15 | 100 | +0.349 | 0.97 / 0.03 / 0.00 |
| ramp35_mu0.8 | tripod | 135 | 15 | 90 | +0.301 | 0.98 / 0.02 / 0.00 |
| ramp35_mu1 | tripod | 135 | 15 | 90 | +0.304 | 0.98 / 0.02 / 0.00 |
| ramp40_mu1 | tripod | 135 | 15 | 90 | +0.229 | 0.99 / 0.01 / 0.00 |
| ramp45_mu1 | tripod | 135 | 15 | 80 | +0.076 | 0.99 / 0.01 / 0.00 |
| rough10-30_s21 | ripple | 135 | 25 | 100 | +0.113 | 0.29 / 0.71 / 0.00 |
| rough10-30_s22 | ripple | 135 | 25 | 100 | +0.187 | 0.30 / 0.69 / 0.00 |
