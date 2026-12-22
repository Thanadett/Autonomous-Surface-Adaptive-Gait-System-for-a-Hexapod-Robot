# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 21:09:17; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 103 | 3/3 (100%) | 0 | 102.6 ± 0.3 | 99 ± 0 | 71.5 ± 0.3 | 73.4 ± 0.3 | 108.1 ± 0.9 | -254.7 ± 23.0 | 3.62 ± 0.02 | 3.00 ± 0.09 | 2.16 ± 0.18 | 1.59 ± 0.18 | 1.00 ± 0.01 | 0.08 ± 0.04 | 0.15 ± 0.06 | 0.1 ± 1.6 |
| tripod_r20_mu080_s20 | 103 | 3/3 (100%) | 0 | 99.5 ± 0.5 | 96 ± 0 | 41.2 ± 0.8 | 43.4 ± 0.2 | 73.5 ± 1.7 | -266.6 ± 34.3 | 3.54 ± 0.05 | 3.05 ± 0.04 | 2.96 ± 0.29 | 1.47 ± 0.36 | 0.96 ± 0.01 | 0.70 ± 0.23 | 16.27 ± 0.07 | 0.5 ± 8.5 |
| tripod_r35_mu080_s20 | 103 | 3/3 (100%) | 0 | 88.7 ± 3.0 | 86 ± 3 | 11.1 ± 0.5 | 12.9 ± 0.1 | 40.0 ± 0.1 | -164.2 ± 123.9 | 3.58 ± 0.01 | 3.06 ± 0.09 | 5.10 ± 0.29 | 3.53 ± 0.05 | 0.96 ± 0.04 | 0.49 ± 0.24 | 31.23 ± 0.03 | 0.8 ± 3.1 |
| ripple_flat_mu080_s20 | 56 | 3/3 (100%) | 0 | 59.5 ± 0.1 | 105 ± 0 | 86.7 ± 0.1 | 88.8 ± 0.1 | 112.5 ± 0.4 | -251.2 ± 23.4 | 4.36 ± 0.01 | 3.36 ± 0.03 | 1.25 ± 0.24 | 1.66 ± 0.16 | 1.08 ± 0.01 | 0.22 ± 0.03 | 0.19 ± 0.04 | 1.6 ± 0.5 |
| ripple_r20_mu080_s20 | 56 | 3/3 (100%) | 0 | 59.1 ± 0.0 | 105 ± 0 | 55.6 ± 0.2 | 57.2 ± 0.5 | 97.9 ± 0.5 | -248.1 ± 24.1 | 4.37 ± 0.01 | 3.32 ± 0.03 | 1.23 ± 0.13 | 1.61 ± 0.13 | 0.85 ± 0.00 | 0.21 ± 0.18 | 16.24 ± 0.01 | -0.1 ± 0.3 |
| ripple_r35_mu080_s20 | 56 | 3/3 (100%) | 0 | 54.9 ± 0.2 | 97 ± 0 | 23.6 ± 0.3 | 25.0 ± 0.2 | 59.9 ± 0.4 | -272.5 ± 33.5 | 4.37 ± 0.02 | 3.22 ± 0.02 | 2.18 ± 0.27 | 1.56 ± 0.18 | 1.01 ± 0.01 | 0.84 ± 0.54 | 31.24 ± 0.04 | 2.0 ± 1.5 |
| wave_flat_mu080_s20 | 24 | 3/3 (100%) | 0 | 25.7 ± 0.0 | 105 ± 0 | 94.6 ± 0.1 | 96.1 ± 0.1 | 143.1 ± 0.8 | -285.3 ± 2.0 | 5.29 ± 0.01 | 4.12 ± 0.04 | 0.58 ± 0.03 | 0.66 ± 0.04 | 0.91 ± 0.03 | 0.19 ± 0.06 | 0.15 ± 0.01 | 1.6 ± 0.7 |
| wave_r20_mu080_s20 | 24 | 3/3 (100%) | 0 | 25.6 ± 0.1 | 105 ± 0 | 63.3 ± 0.4 | 64.6 ± 0.2 | 123.1 ± 0.3 | -187.6 ± 178.2 | 5.27 ± 0.02 | 3.89 ± 0.07 | 0.61 ± 0.08 | 0.72 ± 0.11 | 0.80 ± 0.00 | 0.47 ± 0.13 | 16.26 ± 0.04 | 2.1 ± 1.0 |
| wave_r35_mu080_s20 | 24 | 3/3 (100%) | 0 | 25.1 ± 0.1 | 102 ± 0 | 30.0 ± 0.7 | 31.3 ± 0.5 | 80.5 ± 1.2 | -178.7 ± 179.6 | 5.27 ± 0.03 | 3.81 ± 0.11 | 0.67 ± 0.11 | 0.56 ± 0.10 | 0.92 ± 0.00 | 0.88 ± 0.68 | 31.25 ± 0.04 | 1.1 ± 1.6 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 88% | 100% | 100% | 74% | 89% | 100% |
| tripod_r20_mu080_s20 | 83% | 100% | 100% | 51% | 91% | 99% |
| tripod_r35_mu080_s20 | 100% | 80% | 100% | 49% | 93% | 83% |
| ripple_flat_mu080_s20 | 78% | 93% | 95% | 91% | 100% | 100% |
| ripple_r20_mu080_s20 | 70% | 87% | 97% | 59% | 100% | 100% |
| ripple_r35_mu080_s20 | 68% | 89% | 100% | 54% | 87% | 100% |
| wave_flat_mu080_s20 | 91% | 49% | 86% | 67% | 100% | 100% |
| wave_r20_mu080_s20 | 61% | 54% | 85% | 51% | 100% | 100% |
| wave_r35_mu080_s20 | 72% | 57% | 75% | 68% | 72% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 44% | 50% | 61% | 0.0% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 49% | 68% | 0.0% | 0.1% |
| tripod_r35_mu080_s20 | 33% | 68% | 56% | 0.0% | 0.0% |
| ripple_flat_mu080_s20 | 38% | 98% | 85% | 4.3% | 0.0% |
| ripple_r20_mu080_s20 | 22% | 47% | 65% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 33% | 37% | 48% | 0.0% | 0.1% |
| wave_flat_mu080_s20 | 26% | 94% | 93% | 2.9% | 1.3% |
| wave_r20_mu080_s20 | 23% | 59% | 69% | 0.0% | 0.0% |
| wave_r35_mu080_s20 | 34% | 36% | 54% | 0.0% | 0.0% |
