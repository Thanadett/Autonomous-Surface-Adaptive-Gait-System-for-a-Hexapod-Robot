# AI pipeline - bandit training report (2026-12-22 14:47)

- data: `results/p2_data_fast90`; trials used 748; dropped {'not_fixed': 0, 'context': 0, 'reward': 0}
- reward weights {'speed': 0.25, 'nesm': 0.25, 'slip': 0.25, 'cot': 0.25}; model kernel (h_context 0.08, h_action 0.3); kappa 1.0
- falls in the data: 1 / 748

## Leave-one-terrain-out

Reward prediction on unseen terrains: RMSE 0.155, R² 0.77; the model's gait = the best observed gait on 78% of 55 terrains.

| held-out terrain | n | model gait | best observed gait | mean R tripod / ripple / wave | model action (body / step mm, speed %) |
|---|---:|---|---|---|---|
| patch_mu0.4 | 12 | ripple | ripple | +0.11 / +0.15 / +0.09 | 125 / 15, 100 |
| patch_mu0.6 | 12 | ripple | ripple | +0.09 / +0.12 / +0.05 | 125 / 15, 100 |
| patch_mu0.8 | 191 | ripple | ripple | +0.08 / +0.12 / +0.03 | 125 / 15, 80 |
| patch_mu1 | 12 | ripple | ripple | +0.04 / +0.09 / +0.01 | 125 / 15, 100 |
| ramp10_mu0.5 | 12 | ripple | ripple | +0.09 / +0.11 / +0.07 | 105 / 25, 70 |
| ramp10_mu0.8 | 12 | tripod | ripple | +0.03 / +0.06 / +0.01 | 115 / 20, 100 |
| ramp20_mu0.5 | 12 | ripple | ripple | -0.11 / +0.02 / -0.03 | 95 / 15, 80 |
| ramp20_mu0.8 | 12 | ripple | ripple | -0.02 / +0.00 / -0.06 | 105 / 25, 80 |
| ramp20_mu1 | 12 | ripple | ripple | -0.07 / -0.05 / -0.07 | 95 / 20, 90 |
| ramp30_mu0.8 | 12 | ripple | ripple | -0.15 / -0.06 / -0.11 | 125 / 25, 80 |
| ramp30_mu1 | 12 | ripple | ripple | -0.14 / -0.10 / -0.13 | 105 / 25, 80 |
| ramp35_mu0.8 | 12 | ripple | ripple | -0.31 / -0.15 / -0.16 | 125 / 20, 70 |
| ramp40_mu1 | 12 | ripple | ripple | -0.96 / -0.14 / -0.23 | 125 / 20, 80 |
| rampdn10_mu0.5 | 12 | tripod | tripod | +0.18 / +0.09 / +0.04 | 135 / 25, 80 |
| rampdn10_mu0.8 | 12 | tripod | tripod | +0.07 / +0.06 / -0.00 | 85 / 25, 80 |
| rampdn20_mu0.5 | 12 | ripple | tripod | +0.18 / +0.12 / +0.00 | 135 / 20, 100 |
| rampdn20_mu0.8 | 12 | tripod | tripod | +0.08 / +0.06 / +0.01 | 135 / 20, 70 |
| rampdn20_mu1 | 12 | tripod | tripod | +0.07 / +0.04 / -0.06 | 125 / 20, 60 |
| rampdn30_mu0.8 | 12 | tripod | tripod | +0.16 / +0.02 / -0.05 | 105 / 25, 90 |
| rampdn30_mu1 | 12 | tripod | tripod | +0.09 / +0.02 / -0.06 | 105 / 20, 80 |
| rampdn35_mu0.8 | 12 | tripod | tripod | +0.02 / +0.00 / -0.08 | 105 / 25, 90 |
| rampdn40_mu1 | 12 | tripod | wave | -0.19 / -0.13 / -0.10 | 85 / 20, 80 |
| rough10-20_s101 | 9 | tripod | tripod | -0.03 / -0.22 / -0.28 | 125 / 15, 100 |
| rough10-20_s102 | 9 | tripod | tripod | -0.13 / -0.22 / -0.30 | 125 / 15, 100 |
| rough10-20_s103 | 8 | tripod | tripod | -0.09 / -0.21 / -0.25 | 125 / 15, 100 |
| rough10-20_s104 | 9 | tripod | tripod | -0.03 / -0.19 / -0.25 | 125 / 15, 100 |
| rough10-20_s105 | 9 | ripple | tripod | +0.04 / -0.17 / -0.22 | 125 / 15, 100 |
| rough10-20_s106 | 9 | tripod | tripod | -0.04 / -0.18 / -0.21 | 125 / 15, 100 |
| rough10-20_s107 | 9 | tripod | tripod | +0.02 / -0.18 / -0.31 | 125 / 15, 100 |
| rough10-20_s108 | 9 | tripod | tripod | +0.02 / -0.18 / -0.25 | 125 / 15, 100 |
| rough10-20_s109 | 9 | tripod | tripod | -0.08 / -0.21 / -0.37 | 125 / 15, 100 |
| rough10-20_s110 | 9 | tripod | tripod | -0.02 / -0.18 / -0.22 | 125 / 15, 100 |
| rough10-20_s131 | 12 | tripod | tripod | -0.08 / -0.26 / -0.33 | 125 / 15, 100 |
| rough10-30_s101 | 9 | tripod | tripod | -0.28 / -0.49 / -0.56 | 105 / 35, 100 |
| rough10-30_s102 | 9 | tripod | tripod | -0.34 / -0.52 / -0.56 | 105 / 35, 100 |
| rough10-30_s103 | 9 | tripod | tripod | -0.47 / -0.58 / -0.67 | 115 / 35, 100 |
| rough10-30_s104 | 9 | tripod | ripple | -0.48 / -0.37 / -0.53 | 105 / 35, 100 |
| rough10-30_s105 | 9 | tripod | tripod | -0.18 / -0.24 / -0.35 | 125 / 35, 100 |
| rough10-30_s106 | 9 | tripod | tripod | -0.34 / -0.43 / -0.43 | 105 / 35, 100 |
| rough10-30_s107 | 9 | tripod | tripod | -0.40 / -0.50 / -0.57 | 105 / 35, 100 |
| rough10-30_s108 | 9 | tripod | tripod | -0.07 / -0.28 / -0.38 | 105 / 35, 100 |
| rough10-30_s109 | 9 | tripod | wave | -0.53 / -0.73 / -0.43 | 105 / 35, 100 |
| rough10-30_s110 | 9 | tripod | tripod | -0.21 / -0.34 / -0.41 | 115 / 35, 100 |
| rough10-30_s132 | 12 | tripod | tripod | -0.54 / -0.54 / -0.79 | 115 / 35, 100 |
| rough10-40_s101 | 9 | tripod | ripple | -0.78 / -0.76 / -0.84 | 125 / 35, 90 |
| rough10-40_s102 | 9 | tripod | ripple | -0.93 / -0.84 / -1.01 | 115 / 35, 100 |
| rough10-40_s103 | 9 | ripple | tripod | -0.71 / -0.82 / -0.79 | 115 / 35, 100 |
| rough10-40_s104 | 9 | ripple | ripple | -0.75 / -0.71 / -0.91 | 115 / 35, 100 |
| rough10-40_s105 | 9 | tripod | tripod | -0.42 / -0.48 / -0.55 | 105 / 35, 100 |
| rough10-40_s106 | 9 | tripod | wave | -0.71 / -0.79 / -0.67 | 115 / 35, 100 |
| rough10-40_s107 | 9 | tripod | tripod | -0.53 / -0.68 / -0.84 | 115 / 35, 100 |
| rough10-40_s108 | 9 | ripple | tripod | -0.45 / -0.64 / -0.60 | 115 / 35, 100 |
| rough10-40_s109 | 9 | ripple | ripple | -0.64 / -0.62 / -0.87 | 115 / 35, 100 |
| rough10-40_s110 | 9 | tripod | ripple | -0.64 / -0.64 / -0.64 | 115 / 35, 100 |
| rough10-40_s133 | 12 | tripod | tripod | -0.69 / -0.74 / -0.81 | 115 / 35, 100 |

## Learning curve (LOTO RMSE vs share of the training trials)

| share | RMSE | R² | gait agreement |
|---:|---:|---:|---:|
| 25% | 0.173 | 0.72 | 65% |
| 50% | 0.161 | 0.76 | 73% |
| 75% | 0.155 | 0.77 | 80% |
| 100% | 0.155 | 0.77 | 78% |

75 % -> 100 %: RMSE -0.3% better (< 5 %: data sufficient by the stop rule).

## Final model (all trials): choice per training terrain

| terrain | gait | body (mm) | step (mm) | speed (% of top) | score (mean - κ·std) | P(tripod/ripple/wave) |
|---|---|---:|---:|---:|---:|---|
| patch_mu0.4 | ripple | 125 | 15 | 100 | +0.131 | 0.28 / 0.72 / 0.00 |
| patch_mu0.6 | ripple | 125 | 15 | 100 | +0.130 | 0.28 / 0.72 / 0.00 |
| patch_mu0.8 | ripple | 125 | 15 | 100 | +0.131 | 0.28 / 0.71 / 0.00 |
| patch_mu1 | ripple | 125 | 15 | 100 | +0.130 | 0.28 / 0.72 / 0.00 |
| ramp10_mu0.5 | ripple | 105 | 20 | 90 | +0.064 | 0.38 / 0.59 / 0.03 |
| ramp10_mu0.8 | ripple | 105 | 20 | 90 | +0.064 | 0.38 / 0.59 / 0.03 |
| ramp20_mu0.5 | ripple | 95 | 20 | 90 | -0.000 | 0.04 / 0.94 / 0.02 |
| ramp20_mu0.8 | ripple | 95 | 20 | 90 | -0.000 | 0.04 / 0.94 / 0.02 |
| ramp20_mu1 | ripple | 95 | 20 | 90 | -0.001 | 0.04 / 0.94 / 0.02 |
| ramp30_mu0.8 | ripple | 105 | 25 | 80 | -0.108 | 0.04 / 0.89 / 0.08 |
| ramp30_mu1 | ripple | 105 | 25 | 80 | -0.109 | 0.04 / 0.88 / 0.08 |
| ramp35_mu0.8 | ripple | 125 | 15 | 80 | -0.139 | 0.00 / 0.87 / 0.13 |
| ramp40_mu1 | ripple | 125 | 20 | 80 | -0.168 | 0.00 / 0.96 / 0.04 |
| rampdn10_mu0.5 | tripod | 85 | 25 | 80 | +0.079 | 0.93 / 0.06 / 0.01 |
| rampdn10_mu0.8 | tripod | 85 | 25 | 80 | +0.079 | 0.93 / 0.06 / 0.01 |
| rampdn20_mu0.5 | tripod | 135 | 20 | 70 | +0.117 | 0.80 / 0.20 / 0.00 |
| rampdn20_mu0.8 | tripod | 135 | 20 | 70 | +0.117 | 0.81 / 0.19 / 0.00 |
| rampdn20_mu1 | tripod | 135 | 20 | 70 | +0.117 | 0.79 / 0.20 / 0.00 |
| rampdn30_mu0.8 | tripod | 105 | 20 | 80 | +0.134 | 1.00 / 0.00 / 0.00 |
| rampdn30_mu1 | tripod | 105 | 20 | 80 | +0.134 | 1.00 / 0.00 / 0.00 |
| rampdn35_mu0.8 | tripod | 105 | 25 | 90 | +0.093 | 1.00 / 0.00 / 0.00 |
| rampdn40_mu1 | tripod | 85 | 20 | 80 | -0.076 | 0.58 / 0.39 / 0.03 |
| rough10-20_s101 | tripod | 125 | 15 | 100 | +0.072 | 0.83 / 0.17 / 0.00 |
| rough10-20_s102 | tripod | 125 | 15 | 100 | +0.066 | 0.86 / 0.14 / 0.00 |
| rough10-20_s103 | tripod | 125 | 15 | 100 | +0.073 | 0.83 / 0.17 / 0.00 |
| rough10-20_s104 | tripod | 125 | 15 | 100 | +0.088 | 0.69 / 0.31 / 0.00 |
| rough10-20_s105 | ripple | 125 | 15 | 100 | +0.115 | 0.35 / 0.65 / 0.00 |
| rough10-20_s106 | tripod | 125 | 15 | 100 | +0.061 | 0.88 / 0.12 / 0.00 |
| rough10-20_s107 | tripod | 125 | 15 | 100 | +0.055 | 0.90 / 0.10 / 0.00 |
| rough10-20_s108 | tripod | 125 | 15 | 100 | +0.019 | 0.97 / 0.03 / 0.00 |
| rough10-20_s109 | tripod | 125 | 15 | 100 | +0.075 | 0.81 / 0.19 / 0.00 |
| rough10-20_s110 | tripod | 125 | 15 | 100 | +0.088 | 0.70 / 0.30 / 0.00 |
| rough10-20_s131 | tripod | 125 | 15 | 100 | +0.043 | 0.92 / 0.08 / 0.00 |
| rough10-30_s101 | tripod | 105 | 35 | 100 | -0.239 | 1.00 / 0.00 / 0.00 |
| rough10-30_s102 | tripod | 105 | 35 | 100 | -0.261 | 0.99 / 0.01 / 0.00 |
| rough10-30_s103 | tripod | 105 | 35 | 100 | -0.263 | 0.99 / 0.01 / 0.00 |
| rough10-30_s104 | tripod | 115 | 35 | 100 | -0.252 | 0.99 / 0.01 / 0.00 |
| rough10-30_s105 | tripod | 125 | 35 | 100 | -0.067 | 1.00 / 0.00 / 0.00 |
| rough10-30_s106 | tripod | 105 | 35 | 100 | -0.233 | 1.00 / 0.00 / 0.00 |
| rough10-30_s107 | tripod | 105 | 35 | 100 | -0.235 | 1.00 / 0.00 / 0.00 |
| rough10-30_s108 | tripod | 105 | 35 | 100 | -0.234 | 1.00 / 0.00 / 0.00 |
| rough10-30_s109 | tripod | 105 | 35 | 100 | -0.245 | 0.99 / 0.01 / 0.00 |
| rough10-30_s110 | tripod | 115 | 35 | 100 | -0.215 | 1.00 / 0.00 / 0.00 |
| rough10-30_s132 | tripod | 115 | 35 | 100 | -0.236 | 0.99 / 0.01 / 0.00 |
| rough10-40_s101 | tripod | 125 | 35 | 100 | -0.564 | 0.77 / 0.23 / 0.00 |
| rough10-40_s102 | tripod | 95 | 35 | 50 | -0.575 | 0.93 / 0.07 / 0.00 |
| rough10-40_s103 | ripple | 115 | 35 | 100 | -0.546 | 0.20 / 0.80 / 0.00 |
| rough10-40_s104 | tripod | 95 | 35 | 50 | -0.551 | 0.99 / 0.01 / 0.00 |
| rough10-40_s105 | tripod | 105 | 35 | 100 | -0.250 | 0.99 / 0.01 / 0.00 |
| rough10-40_s106 | tripod | 115 | 35 | 100 | -0.545 | 0.59 / 0.01 / 0.40 |
| rough10-40_s107 | tripod | 115 | 35 | 100 | -0.472 | 1.00 / 0.00 / 0.00 |
| rough10-40_s108 | tripod | 125 | 35 | 100 | -0.498 | 0.78 / 0.22 / 0.00 |
| rough10-40_s109 | ripple | 115 | 35 | 100 | -0.530 | 0.27 / 0.73 / 0.00 |
| rough10-40_s110 | tripod | 95 | 35 | 50 | -0.555 | 0.92 / 0.05 / 0.03 |
| rough10-40_s133 | tripod | 115 | 35 | 100 | -0.530 | 0.84 / 0.15 / 0.01 |
