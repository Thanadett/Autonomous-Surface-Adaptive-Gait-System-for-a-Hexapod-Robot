# AI pipeline - bandit training report (2026-12-18 18:49)

- data: `results/ai_collect`; trials used 297; dropped {'not_fixed': 0, 'context': 11, 'reward': 0}
- reward weights {'speed': 0.25, 'nesm': 0.25, 'slip': 0.25, 'cot': 0.25}; model kernel (h_context 0.15, h_action 0.3); kappa 1.0
- falls in the data: 5 / 297

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.353, R² 0.25; the model's gait = the best observed gait on 73% of 15 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.5 | 10 | tripod | ripple | +0.12 / +0.14 / +0.12 | 95 / 20, 100 |
| patch_mu0.8 | 62 | ripple | ripple | +0.12 / +0.13 / +0.05 | 105 / 15, 80 |
| patch_mu1 | 10 | tripod | tripod | +0.10 / +0.09 / +0.04 | 95 / 20, 100 |
| ramp15_mu0.5 | 10 | tripod | ripple | -0.05 / +0.06 / +0.04 | 95 / 20, 100 |
| ramp15_mu0.8 | 22 | ripple | ripple | +0.03 / +0.07 / +0.02 | 95 / 20, 70 |
| ramp15_mu1 | 10 | tripod | ripple | -0.02 / -0.00 / -0.01 | 95 / 20, 100 |
| ramp30_mu0.5 | 10 | ripple | ripple | -1.23 / -0.93 / -0.95 | 105 / 25, 100 |
| ramp30_mu0.8 | 22 | ripple | ripple | -0.12 / -0.05 / -0.09 | 115 / 20, 100 |
| ramp30_mu1 | 22 | ripple | ripple | -0.15 / -0.06 / -0.10 | 105 / 25, 100 |
| ramp35_mu0.8 | 22 | ripple | ripple | -0.14 / -0.11 / -0.13 | 115 / 25, 100 |
| ramp35_mu1 | 22 | ripple | ripple | -0.15 / -0.09 / -0.13 | 115 / 25, 100 |
| ramp40_mu1 | 22 | ripple | ripple | -0.19 / -0.12 / -0.17 | 115 / 25, 100 |
| ramp45_mu1 | 5 | ripple | tripod | -2.00 / -2.00 / -2.00 | 115 / 20, 90 |
| rough10-30_s21 | 24 | tripod | tripod | -0.40 / -0.65 / -0.98 | 105 / 30, 80 |
| rough10-30_s22 | 24 | tripod | tripod | -0.27 / -0.57 / -1.00 | 105 / 30, 80 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.434 | -0.14 | 67% |
| 50% | 0.403 | 0.02 | 47% |
| 75% | 0.392 | 0.07 | 53% |
| 100% | 0.353 | 0.25 | 73% |

75 % -> 100 %: RMSE +9.9% better (>= 5 %: more data would still help).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.5 | tripod | 95 | 20 | 100 | +0.132 | 0.54 / 0.39 / 0.07 |
| patch_mu0.8 | tripod | 95 | 20 | 100 | +0.131 | 0.54 / 0.39 / 0.07 |
| patch_mu1 | tripod | 95 | 20 | 100 | +0.132 | 0.54 / 0.39 / 0.07 |
| ramp15_mu0.5 | tripod | 95 | 20 | 100 | +0.014 | 0.46 / 0.43 / 0.10 |
| ramp15_mu0.8 | tripod | 95 | 20 | 100 | +0.014 | 0.46 / 0.43 / 0.10 |
| ramp15_mu1 | tripod | 95 | 20 | 100 | +0.014 | 0.46 / 0.43 / 0.11 |
| ramp30_mu0.5 | ripple | 115 | 20 | 100 | -0.076 | 0.29 / 0.59 / 0.13 |
| ramp30_mu0.8 | ripple | 115 | 20 | 100 | -0.075 | 0.28 / 0.59 / 0.13 |
| ramp30_mu1 | ripple | 115 | 20 | 100 | -0.075 | 0.28 / 0.59 / 0.13 |
| ramp35_mu0.8 | ripple | 115 | 25 | 100 | -0.092 | 0.31 / 0.55 / 0.15 |
| ramp35_mu1 | ripple | 115 | 25 | 100 | -0.092 | 0.31 / 0.55 / 0.15 |
| ramp40_mu1 | ripple | 115 | 25 | 100 | -0.120 | 0.37 / 0.47 / 0.16 |
| ramp45_mu1 | tripod | 95 | 20 | 100 | -0.147 | 0.43 / 0.40 / 0.17 |
| rough10-30_s21 | tripod | 105 | 30 | 80 | -0.129 | 0.78 / 0.20 / 0.02 |
| rough10-30_s22 | tripod | 105 | 30 | 80 | -0.041 | 0.83 / 0.15 / 0.02 |
