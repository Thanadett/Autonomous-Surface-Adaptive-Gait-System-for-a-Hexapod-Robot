# Sim-to-real checks on logged trials (D1, D2)

- data: `results/ai_collect`, 362 trials with a fixed action; nothing new was simulated

## D1 - reward from on-board signals vs reward v2

Criterion (plan): Spearman >= 0.8 within each terrain and the same best gait. Loss / regret are in v2 reward units, 0 = nothing lost.

| reward | terrains | median rho | min rho | rho >= 0.8 | same best gait | mean gait loss | mean action regret |
|---|---:|---:|---:|---:|---:|---:|---:|
| speed + CoT (reward v2 on the robot as it is now) | 17 | 0.55 | -0.41 | 7 | 5 | 0.050 | 0.054 |
| + NESM (switches) | 17 | 0.48 | -0.56 | 4 | 5 | 0.033 | 0.038 |
| + NESM (planned stance) | 17 | 0.71 | -0.01 | 8 | 6 | 0.032 | 0.044 |
| + NESM (switches) + distance ratio | 17 | 0.62 | -0.56 | 5 | 5 | 0.033 | 0.038 |
| + NESM (switches) + slip_index | 17 | 0.44 | -0.59 | 4 | 5 | 0.033 | 0.039 |
| + NESM (switches) + both slip proxies | 17 | 0.44 | -0.56 | 5 | 5 | 0.033 | 0.039 |
| + NESM (planned stance) + distance ratio | 17 | 0.85 | 0.07 | 9 | 5 | 0.033 | 0.037 |
| [v2 without slip] | 17 | 0.89 | -0.02 | 10 | 6 | 0.032 | 0.022 |
| [v2 with slip replaced by distance ratio] | 17 | 0.89 | 0.33 | 10 | 7 | 0.026 | 0.015 |
| [v2 with NESM replaced by switches] | 17 | 0.87 | -0.28 | 10 | 11 | 0.013 | 0.026 |

### Per terrain: + NESM (switches) + distance ratio

| terrain | n | rho | best gait v2 | best gait | gait loss | action regret |
|---|---:|---:|---|---|---:|---:|
| patch_mu0.5 | 10 | 0.20 | ripple | tripod | 0.026 | 0.028 |
| patch_mu0.8 | 62 | 0.62 | ripple | tripod | 0.010 | 0.000 |
| patch_mu1 | 10 | 0.61 | tripod | tripod | 0.000 | 0.000 |
| ramp15_mu0.5 | 10 | -0.56 | ripple | tripod | 0.113 | 0.126 |
| ramp15_mu0.8 | 25 | 0.46 | ripple | tripod | 0.037 | 0.014 |
| ramp15_mu1 | 10 | 0.30 | ripple | tripod | 0.017 | 0.003 |
| ramp30_mu0.5 | 10 | 0.42 | ripple | wave | 0.020 | 0.037 |
| ramp30_mu0.8 | 25 | 0.38 | ripple | tripod | 0.066 | 0.052 |
| ramp30_mu1 | 25 | 0.45 | ripple | tripod | 0.090 | 0.059 |
| ramp35_mu0.8 | 25 | 0.63 | ripple | tripod | 0.036 | 0.030 |
| ramp35_mu1 | 25 | 0.71 | ripple | tripod | 0.063 | 0.049 |
| ramp40_mu1 | 25 | 0.70 | ripple | tripod | 0.060 | 0.030 |
| rough10-30_s21 | 24 | 0.95 | tripod | tripod | 0.000 | 0.000 |
| rough10-30_s22 | 24 | 0.93 | tripod | tripod | 0.000 | 0.007 |
| rough10-30_s23 | 12 | 0.98 | tripod | tripod | 0.000 | 0.129 |
| rough10-30_s24 | 12 | 0.89 | tripod | tripod | 0.000 | 0.088 |
| rough10-30_s25 | 12 | 0.97 | ripple | tripod | 0.029 | 0.000 |

### Per terrain: + NESM (switches) + both slip proxies

| terrain | n | rho | best gait v2 | best gait | gait loss | action regret |
|---|---:|---:|---|---|---:|---:|
| patch_mu0.5 | 10 | 0.14 | ripple | tripod | 0.026 | 0.028 |
| patch_mu0.8 | 62 | 0.61 | ripple | tripod | 0.010 | 0.000 |
| patch_mu1 | 10 | 0.65 | tripod | tripod | 0.000 | 0.000 |
| ramp15_mu0.5 | 10 | -0.56 | ripple | tripod | 0.113 | 0.126 |
| ramp15_mu0.8 | 25 | 0.47 | ripple | tripod | 0.037 | 0.014 |
| ramp15_mu1 | 10 | 0.32 | ripple | tripod | 0.017 | 0.003 |
| ramp30_mu0.5 | 10 | 0.44 | ripple | wave | 0.020 | 0.037 |
| ramp30_mu0.8 | 25 | 0.11 | ripple | tripod | 0.066 | 0.052 |
| ramp30_mu1 | 25 | 0.10 | ripple | tripod | 0.090 | 0.059 |
| ramp35_mu0.8 | 25 | 0.34 | ripple | tripod | 0.036 | 0.030 |
| ramp35_mu1 | 25 | 0.39 | ripple | tripod | 0.063 | 0.054 |
| ramp40_mu1 | 25 | 0.28 | ripple | tripod | 0.060 | 0.030 |
| rough10-30_s21 | 24 | 0.96 | tripod | tripod | 0.000 | 0.000 |
| rough10-30_s22 | 24 | 0.89 | tripod | tripod | 0.000 | 0.007 |
| rough10-30_s23 | 12 | 0.88 | tripod | tripod | 0.000 | 0.129 |
| rough10-30_s24 | 12 | 0.87 | tripod | tripod | 0.000 | 0.088 |
| rough10-30_s25 | 12 | 0.87 | ripple | tripod | 0.029 | 0.000 |

On-board NESM p5 minus ground truth (mm), median [p10, p90]: switches -3.0 [-39.9, -0.1]; planned stance -0.4 [-1.1, +41.7]

## D2 - context features (kernel model, reward v2)

Left: one terrain held out. Right: one friction value held out (3 folds).

| context | RMSE | R2 | gait agreement | gait loss | RMSE (mu) | agreement (mu) |
|---|---:|---:|---:|---:|---:|---:|
| camera, 4 features (current model) | 0.332 | 0.31 | 15/18 | 0.003 | 0.465 | 13/18 |
| slope pitch + roughness | 0.360 | 0.19 | 14/18 | 0.004 | 0.497 | 14/18 |
| slope pitch only | 0.412 | -0.07 | 14/18 | 0.004 | 0.526 | 14/18 |
| without slope | 0.345 | 0.25 | 12/18 | 0.006 | 0.442 | 8/18 |
| without roughness and step | 0.411 | -0.06 | 14/18 | 0.004 | 0.526 | 14/18 |
| body pitch from the IMU only (no camera) | 0.413 | -0.07 | 14/18 | 0.004 | 0.530 | 15/18 |
| camera + noise (0.15 of full scale) | 0.394 | 0.02 | 13/18 | 0.018 | 0.480 | 12/18 |
| camera + tilt_variance felt before | 0.315 | 0.38 | 16/18 | 0.003 | 0.426 | 14/18 |
| camera + slip_index felt before | 0.319 | 0.36 | 12/18 | 0.027 | 0.434 | 9/18 |
| camera + both felt before | 0.316 | 0.37 | 13/18 | 0.027 | 0.421 | 8/18 |
| [LEAK, for reference: own slip_index] | 0.297 | 0.44 | 14/18 | 0.005 | 0.415 | 12/18 |

### Does slip_index while walking tell friction apart?

| slope | mu | n | median slip_index | p10 - p90 |
|---:|---:|---:|---:|---|
| 0 | 0.5 | 10 | 0.126 | 0.043 - 0.283 |
| 0 | 0.8 | 62 | 0.114 | 0.045 - 0.187 |
| 0 | 1.0 | 10 | 0.121 | 0.046 - 0.193 |
| 35 | 0.8 | 25 | 0.183 | 0.049 - 0.255 |
| 35 | 1.0 | 25 | 0.184 | 0.047 - 0.274 |
| 40 | 1.0 | 25 | 0.184 | 0.048 - 0.266 |
