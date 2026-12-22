# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 20:03:45; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.7 ± 0.1 | 103 ± 0 | 60.3 ± 1.0 | 63.7 ± 1.3 | 111.0 ± 2.1 | 54.4 ± 0.7 | 3.71 ± 0.05 | 3.22 ± 0.15 | 5.20 ± 1.52 | 3.77 ± 1.87 | 1.00 ± 0.00 | 0.11 ± 0.02 | 0.26 ± 0.11 | 1.3 ± 1.4 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.4 ± 1.1 | 100 ± 1 | 29.8 ± 0.7 | 33.2 ± 0.5 | 78.1 ± 1.5 | 25.6 ± 0.3 | 3.57 ± 0.05 | 3.18 ± 0.11 | 5.30 ± 0.37 | 2.00 ± 0.35 | 0.92 ± 0.01 | 0.56 ± 0.21 | 16.67 ± 0.02 | 0.2 ± 3.9 |
| tripod_r35_mu080_s20 | 141 | 0/3 (0%) | 0 | 35.9 ± 4.8 | 25 ± 3 | -7.2 ± 1.5 | 1.9 ± 3.9 | 46.6 ± 1.2 | -23.9 ± 2.1 | 3.59 ± 0.04 | 2.86 ± 0.11 | 43.69 ± 2.70 | 41.26 ± 2.70 | 3.16 ± 0.42 | 0.62 ± 0.12 | 31.91 ± 0.05 | -1.6 ± 14.0 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.8 ± 0.2 | 105 ± 0 | 87.6 ± 0.4 | 91.0 ± 0.5 | 120.8 ± 0.5 | -3.0 ± 2.5 | 4.39 ± 0.01 | 3.67 ± 0.10 | 2.21 ± 0.22 | 3.26 ± 0.37 | 1.08 ± 0.02 | 0.31 ± 0.02 | 0.41 ± 0.09 | 1.2 ± 2.3 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 56.3 ± 0.3 | 59.5 ± 0.2 | 105.4 ± 0.3 | 13.0 ± 0.3 | 4.38 ± 0.01 | 3.35 ± 0.01 | 2.00 ± 0.24 | 3.69 ± 0.36 | 0.82 ± 0.01 | 0.16 ± 0.16 | 16.65 ± 0.03 | 1.1 ± 2.4 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 78.7 ± 0.6 | 100 ± 1 | 23.7 ± 0.3 | 26.6 ± 0.2 | 66.2 ± 0.8 | 20.4 ± 0.2 | 4.39 ± 0.01 | 3.31 ± 0.05 | 3.70 ± 0.24 | 2.72 ± 0.19 | 0.97 ± 0.00 | 0.94 ± 0.39 | 31.64 ± 0.02 | 2.2 ± 1.7 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.2 ± 0.1 | 105 ± 0 | 102.6 ± 0.3 | 105.1 ± 0.2 | 148.2 ± 2.2 | -1.7 ± 1.2 | 5.21 ± 0.03 | 4.51 ± 0.11 | 2.07 ± 1.10 | 2.17 ± 1.10 | 1.06 ± 0.06 | 0.30 ± 0.05 | 0.23 ± 0.04 | 1.8 ± 0.7 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 69.8 ± 0.6 | 72.5 ± 0.0 | 127.3 ± 0.4 | 11.0 ± 1.7 | 5.19 ± 0.01 | 4.29 ± 0.06 | 1.27 ± 0.14 | 1.17 ± 0.13 | 0.86 ± 0.01 | 0.79 ± 0.39 | 16.69 ± 0.06 | 3.0 ± 0.5 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.2 ± 0.2 | 102 ± 0 | 35.5 ± 0.6 | 38.1 ± 0.0 | 84.8 ± 0.1 | 28.6 ± 3.1 | 5.20 ± 0.00 | 4.12 ± 0.11 | 1.49 ± 0.31 | 1.01 ± 0.20 | 0.97 ± 0.02 | 1.14 ± 0.83 | 31.67 ± 0.04 | 1.2 ± 1.4 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 54% | 69% | 95% | 101% | 100% | 99% |
| tripod_r20_mu080_s20 | 100% | 81% | 100% | 98% | 97% | 99% |
| tripod_r35_mu080_s20 | 62% | 76% | 100% | 101% | 104% | 100% |
| ripple_flat_mu080_s20 | 69% | 73% | 100% | 101% | 101% | 101% |
| ripple_r20_mu080_s20 | 66% | 96% | 100% | 62% | 100% | 99% |
| ripple_r35_mu080_s20 | 64% | 76% | 95% | 62% | 89% | 99% |
| wave_flat_mu080_s20 | 59% | 86% | 100% | 87% | 100% | 100% |
| wave_r20_mu080_s20 | 70% | 100% | 100% | 47% | 100% | 100% |
| wave_r35_mu080_s20 | 70% | 83% | 89% | 72% | 99% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 60% | 61% | 0.2% | 0.2% |
| tripod_r20_mu080_s20 | 25% | 59% | 71% | 0.0% | 0.1% |
| tripod_r35_mu080_s20 | 39% | 66% | 53% | 0.2% | 0.2% |
| ripple_flat_mu080_s20 | 37% | 99% | 81% | 6.2% | 0.3% |
| ripple_r20_mu080_s20 | 23% | 61% | 62% | 0.1% | 0.0% |
| ripple_r35_mu080_s20 | 35% | 42% | 46% | 0.0% | 0.1% |
| wave_flat_mu080_s20 | 31% | 94% | 90% | 3.7% | 0.9% |
| wave_r20_mu080_s20 | 25% | 67% | 66% | 0.0% | 0.0% |
| wave_r35_mu080_s20 | 37% | 50% | 56% | 0.0% | 0.0% |
