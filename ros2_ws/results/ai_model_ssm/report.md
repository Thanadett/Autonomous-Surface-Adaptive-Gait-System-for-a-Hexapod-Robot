# AI pipeline - bandit training report (2026-12-18 16:46)

- data: `results/ai_collect`; trials used 209; dropped {'not_fixed': 0, 'context': 11, 'reward': 0}
- reward weights {'speed': 0.2, 'ssm': 0.6, 'cot': 0.2}; ridge 5.0; ensemble 20; kappa 2.0
- falls in the data: 5 / 209

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.429, R² 0.00; the model's gait = the best observed gait on 47% of 15 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.5 | 10 | ripple | ripple | +0.59 / +0.59 / +0.57 | 135 / 25, 90 |
| patch_mu0.8 | 46 | tripod | ripple | +0.56 / +0.56 / +0.53 | 135 / 25, 90 |
| patch_mu1 | 10 | ripple | ripple | +0.55 / +0.56 / +0.53 | 135 / 25, 100 |
| ramp15_mu0.5 | 10 | ripple | wave | +0.49 / +0.49 / +0.50 | 125 / 20, 80 |
| ramp15_mu0.8 | 10 | tripod | ripple | +0.45 / +0.48 / +0.47 | 135 / 25, 70 |
| ramp15_mu1 | 10 | tripod | wave | +0.43 / +0.46 / +0.47 | 135 / 20, 90 |
| ramp30_mu0.5 | 10 | tripod | ripple | -0.64 / -0.06 / -0.14 | 135 / 20, 60 |
| ramp30_mu0.8 | 10 | tripod | ripple | +0.24 / +0.29 / +0.27 | 135 / 20, 60 |
| ramp30_mu1 | 10 | tripod | ripple | +0.23 / +0.28 / +0.27 | 135 / 20, 60 |
| ramp35_mu0.8 | 10 | tripod | tripod | +0.22 / +0.16 / +0.21 | 135 / 25, 80 |
| ramp35_mu1 | 10 | tripod | tripod | +0.20 / +0.19 / +0.18 | 125 / 20, 60 |
| ramp40_mu1 | 10 | tripod | ripple | +0.10 / +0.14 / +0.06 | 135 / 20, 80 |
| ramp45_mu1 | 5 | tripod | tripod | -1.50 / -1.50 / -1.50 | 135 / 20, 100 |
| rough10-30_s21 | 24 | tripod | tripod | -0.14 / -0.26 / -0.39 | 135 / 20, 100 |
| rough10-30_s22 | 24 | tripod | tripod | -0.07 / -0.22 / -0.39 | 135 / 25, 80 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.490 | -0.30 | 27% |
| 50% | 0.479 | -0.24 | 27% |
| 75% | 0.446 | -0.08 | 27% |
| 100% | 0.429 | 0.00 | 47% |

75 % -> 100 %: RMSE +3.8% better (< 5 %: data sufficient by the stop rule).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.5 | tripod | 135 | 30 | 80 | +0.407 | 0.51 / 0.42 / 0.07 |
| patch_mu0.8 | tripod | 135 | 30 | 80 | +0.406 | 0.51 / 0.42 / 0.07 |
| patch_mu1 | tripod | 135 | 30 | 80 | +0.406 | 0.51 / 0.42 / 0.07 |
| ramp15_mu0.5 | tripod | 135 | 25 | 80 | +0.369 | 0.65 / 0.29 / 0.06 |
| ramp15_mu0.8 | tripod | 135 | 25 | 80 | +0.367 | 0.65 / 0.29 / 0.06 |
| ramp15_mu1 | tripod | 135 | 25 | 80 | +0.370 | 0.65 / 0.29 / 0.06 |
| ramp30_mu0.5 | tripod | 135 | 20 | 70 | +0.239 | 0.67 / 0.23 / 0.09 |
| ramp30_mu0.8 | tripod | 135 | 20 | 70 | +0.258 | 0.64 / 0.22 / 0.14 |
| ramp30_mu1 | tripod | 135 | 20 | 70 | +0.258 | 0.64 / 0.22 / 0.14 |
| ramp35_mu0.8 | tripod | 135 | 20 | 70 | +0.189 | 0.57 / 0.21 / 0.22 |
| ramp35_mu1 | tripod | 135 | 20 | 70 | +0.190 | 0.57 / 0.21 / 0.22 |
| ramp40_mu1 | tripod | 135 | 15 | 70 | +0.105 | 0.46 / 0.23 / 0.31 |
| ramp45_mu1 | tripod | 135 | 15 | 70 | -0.003 | 0.48 / 0.23 / 0.30 |
| rough10-30_s21 | tripod | 135 | 30 | 80 | +0.249 | 0.48 / 0.46 / 0.06 |
| rough10-30_s22 | tripod | 135 | 30 | 80 | +0.287 | 0.49 / 0.44 / 0.06 |
