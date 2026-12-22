# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:20:39; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.3 ± 0.4 | 102 ± 0 | 73.5 ± 0.3 | 77.3 ± 2.7 | 117.7 ± 6.9 | 67.9 ± 0.1 | 3.74 ± 0.17 | 3.31 ± 0.28 | 9.64 ± 9.92 | 8.78 ± 10.18 | 1.05 ± 0.04 | 0.11 ± 0.03 | 0.39 ± 0.19 | -1.4 ± 0.7 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.7 ± 1.7 | 100 ± 1 | 47.1 ± 0.6 | 50.4 ± 0.4 | 94.3 ± 1.1 | 43.8 ± 0.3 | 3.59 ± 0.00 | 3.14 ± 0.01 | 5.50 ± 0.36 | 1.94 ± 0.46 | 0.95 ± 0.02 | 0.46 ± 0.06 | 16.66 ± 0.03 | 0.5 ± 1.0 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 128.6 ± 4.2 | 91 ± 3 | 16.5 ± 0.5 | 19.3 ± 0.4 | 59.6 ± 1.4 | 12.8 ± 0.9 | 3.62 ± 0.09 | 3.22 ± 0.17 | 10.98 ± 3.69 | 7.91 ± 4.44 | 0.95 ± 0.06 | 0.65 ± 0.35 | 31.65 ± 0.04 | 1.8 ± 3.7 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 103.2 ± 0.3 | 105.8 ± 0.6 | 123.9 ± 1.0 | -7.1 ± 0.4 | 4.39 ± 0.01 | 3.74 ± 0.04 | 2.07 ± 0.14 | 2.93 ± 0.17 | 1.08 ± 0.02 | 0.47 ± 0.11 | 0.75 ± 0.23 | -1.1 ± 1.3 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.4 ± 0.2 | 105 ± 0 | 74.0 ± 0.1 | 76.9 ± 0.7 | 118.2 ± 4.6 | 2.6 ± 0.8 | 4.50 ± 0.13 | 3.73 ± 0.23 | 10.34 ± 9.20 | 11.29 ± 9.11 | 0.95 ± 0.12 | 0.13 ± 0.06 | 16.65 ± 0.02 | -2.4 ± 0.6 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.7 ± 1.1 | 101 ± 1 | 39.7 ± 0.5 | 42.8 ± 0.3 | 82.3 ± 0.5 | 18.9 ± 0.5 | 4.38 ± 0.01 | 3.35 ± 0.09 | 3.22 ± 0.40 | 2.89 ± 0.12 | 0.96 ± 0.02 | 1.08 ± 0.56 | 31.64 ± 0.03 | 1.0 ± 0.7 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.6 ± 0.1 | 120.5 ± 0.3 | 150.7 ± 1.2 | 0.7 ± 0.1 | 5.21 ± 0.02 | 4.50 ± 0.05 | 2.11 ± 0.81 | 2.22 ± 0.86 | 1.10 ± 0.03 | 0.35 ± 0.01 | 0.35 ± 0.06 | 0.4 ± 1.2 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.5 ± 0.7 | 90.3 ± 0.1 | 139.1 ± 0.5 | 2.2 ± 2.3 | 5.21 ± 0.01 | 4.47 ± 0.06 | 1.87 ± 0.18 | 1.77 ± 0.19 | 0.88 ± 0.01 | 0.86 ± 0.67 | 16.69 ± 0.06 | 2.3 ± 0.5 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.2 ± 0.1 | 102 ± 0 | 51.7 ± 0.7 | 54.2 ± 0.0 | 102.1 ± 1.5 | 17.1 ± 1.5 | 5.21 ± 0.03 | 4.21 ± 0.10 | 1.91 ± 1.13 | 1.42 ± 1.04 | 1.01 ± 0.04 | 0.98 ± 0.80 | 31.66 ± 0.04 | 2.3 ± 1.2 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 72% | 79% | 100% | 64% | 100% | 94% |
| tripod_r20_mu080_s20 | 65% | 78% | 100% | 62% | 100% | 99% |
| tripod_r35_mu080_s20 | 67% | 88% | 100% | 57% | 100% | 90% |
| ripple_flat_mu080_s20 | 72% | 85% | 100% | 86% | 101% | 100% |
| ripple_r20_mu080_s20 | 68% | 82% | 100% | 72% | 100% | 100% |
| ripple_r35_mu080_s20 | 74% | 91% | 100% | 52% | 100% | 93% |
| wave_flat_mu080_s20 | 74% | 96% | 100% | 69% | 100% | 100% |
| wave_r20_mu080_s20 | 61% | 72% | 100% | 68% | 100% | 100% |
| wave_r35_mu080_s20 | 63% | 83% | 100% | 70% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 71% | 61% | 0.1% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 69% | 76% | 0.1% | 0.1% |
| tripod_r35_mu080_s20 | 33% | 74% | 63% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 36% | 100% | 91% | 9.2% | 1.6% |
| ripple_r20_mu080_s20 | 21% | 80% | 74% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 34% | 52% | 54% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 32% | 99% | 92% | 5.5% | 3.2% |
| wave_r20_mu080_s20 | 24% | 83% | 79% | 0.5% | 0.0% |
| wave_r35_mu080_s20 | 38% | 61% | 59% | 0.0% | 0.0% |
