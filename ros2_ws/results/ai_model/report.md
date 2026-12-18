# AI pipeline - bandit training report (2026-12-18 20:50)

- data: `results/ai_collect`; trials used 351; dropped {'not_fixed': 0, 'context': 11, 'reward': 0}
- reward weights {'speed': 0.25, 'nesm': 0.25, 'slip': 0.25, 'cot': 0.25}; model kernel (h_context 0.15, h_action 0.3); kappa 1.0
- falls in the data: 5 / 351

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.332, R² 0.31; the model's gait = the best observed gait on 83% of 18 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.5 | 10 | tripod | ripple | +0.12 / +0.14 / +0.12 | 95 / 20, 100 |
| patch_mu0.8 | 62 | ripple | ripple | +0.12 / +0.13 / +0.05 | 105 / 15, 80 |
| patch_mu1 | 10 | tripod | tripod | +0.10 / +0.09 / +0.04 | 95 / 20, 100 |
| ramp15_mu0.5 | 10 | ripple | ripple | -0.05 / +0.06 / +0.04 | 105 / 20, 100 |
| ramp15_mu0.8 | 25 | ripple | ripple | +0.04 / +0.08 / +0.02 | 95 / 20, 70 |
| ramp15_mu1 | 10 | ripple | ripple | -0.02 / -0.00 / -0.01 | 105 / 20, 100 |
| ramp30_mu0.5 | 10 | ripple | ripple | -1.23 / -0.93 / -0.95 | 105 / 25, 100 |
| ramp30_mu0.8 | 25 | ripple | ripple | -0.11 / -0.04 / -0.09 | 105 / 25, 100 |
| ramp30_mu1 | 25 | ripple | ripple | -0.14 / -0.05 / -0.10 | 105 / 25, 100 |
| ramp35_mu0.8 | 25 | ripple | ripple | -0.14 / -0.10 / -0.13 | 105 / 25, 100 |
| ramp35_mu1 | 25 | ripple | ripple | -0.14 / -0.08 / -0.13 | 105 / 25, 100 |
| ramp40_mu1 | 25 | ripple | ripple | -0.18 / -0.12 / -0.17 | 105 / 25, 100 |
| ramp45_mu1 | 5 | ripple | tripod | -2.00 / -2.00 / -2.00 | 105 / 20, 100 |
| rough10-30_s21 | 24 | tripod | tripod | -0.40 / -0.65 / -0.98 | 105 / 30, 80 |
| rough10-30_s22 | 24 | tripod | tripod | -0.27 / -0.57 / -1.00 | 105 / 30, 80 |
| rough10-30_s23 | 12 | tripod | tripod | -0.12 / -0.15 / -0.56 | 125 / 35, 90 |
| rough10-30_s24 | 12 | tripod | tripod | -0.26 / -0.36 / -0.95 | 125 / 35, 90 |
| rough10-30_s25 | 12 | tripod | ripple | -0.27 / -0.24 / -1.00 | 105 / 30, 80 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.402 | -0.02 | 67% |
| 50% | 0.358 | 0.19 | 67% |
| 75% | 0.344 | 0.26 | 78% |
| 100% | 0.332 | 0.31 | 83% |

75 % -> 100 %: RMSE +3.5% better (< 5 %: data sufficient by the stop rule).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.5 | tripod | 95 | 20 | 100 | +0.128 | 0.70 / 0.30 / 0.00 |
| patch_mu0.8 | tripod | 95 | 20 | 100 | +0.127 | 0.70 / 0.30 / 0.00 |
| patch_mu1 | tripod | 95 | 20 | 100 | +0.127 | 0.70 / 0.30 / 0.00 |
| ramp15_mu0.5 | ripple | 105 | 20 | 100 | +0.044 | 0.32 / 0.68 / 0.00 |
| ramp15_mu0.8 | ripple | 105 | 20 | 100 | +0.044 | 0.32 / 0.68 / 0.00 |
| ramp15_mu1 | ripple | 105 | 20 | 100 | +0.044 | 0.32 / 0.68 / 0.00 |
| ramp30_mu0.5 | ripple | 105 | 25 | 100 | -0.059 | 0.10 / 0.89 / 0.01 |
| ramp30_mu0.8 | ripple | 105 | 25 | 100 | -0.058 | 0.10 / 0.90 / 0.01 |
| ramp30_mu1 | ripple | 105 | 25 | 100 | -0.058 | 0.10 / 0.90 / 0.01 |
| ramp35_mu0.8 | ripple | 105 | 25 | 100 | -0.075 | 0.13 / 0.85 / 0.01 |
| ramp35_mu1 | ripple | 105 | 25 | 100 | -0.075 | 0.13 / 0.85 / 0.01 |
| ramp40_mu1 | ripple | 105 | 25 | 100 | -0.110 | 0.31 / 0.67 / 0.03 |
| ramp45_mu1 | tripod | 95 | 15 | 100 | -0.143 | 0.56 / 0.41 / 0.03 |
| rough10-30_s21 | tripod | 105 | 30 | 80 | -0.120 | 0.98 / 0.02 / 0.00 |
| rough10-30_s22 | tripod | 105 | 30 | 80 | -0.049 | 0.98 / 0.02 / 0.00 |
| rough10-30_s23 | tripod | 125 | 35 | 90 | -0.125 | 0.99 / 0.01 / 0.00 |
| rough10-30_s24 | tripod | 125 | 35 | 90 | -0.130 | 0.99 / 0.01 / 0.00 |
| rough10-30_s25 | tripod | 105 | 30 | 80 | -0.119 | 0.98 / 0.02 / 0.00 |
