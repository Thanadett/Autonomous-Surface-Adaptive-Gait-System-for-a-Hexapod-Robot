# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:20:53; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.4 ± 0.5 | 102 ± 0 | 73.2 ± 0.6 | 76.8 ± 0.6 | 115.0 ± 3.0 | 67.6 ± 0.8 | 3.67 ± 0.09 | 3.21 ± 0.07 | 5.51 ± 1.17 | 4.29 ± 1.66 | 1.03 ± 0.01 | 0.12 ± 0.05 | 0.24 ± 0.19 | -0.2 ± 0.2 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 142.2 ± 1.1 | 101 ± 1 | 46.9 ± 0.6 | 50.4 ± 1.4 | 96.1 ± 3.3 | 42.7 ± 0.7 | 3.65 ± 0.10 | 3.26 ± 0.13 | 6.97 ± 3.20 | 4.32 ± 4.67 | 0.96 ± 0.01 | 0.48 ± 0.16 | 16.66 ± 0.02 | -0.0 ± 3.0 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 128.3 ± 1.7 | 91 ± 1 | 16.3 ± 0.6 | 19.9 ± 0.3 | 59.7 ± 0.5 | 13.2 ± 0.4 | 3.61 ± 0.04 | 3.20 ± 0.10 | 10.72 ± 1.24 | 7.46 ± 1.80 | 0.94 ± 0.02 | 0.66 ± 0.20 | 31.64 ± 0.02 | 1.2 ± 3.7 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 103.1 ± 0.4 | 105.9 ± 0.6 | 124.3 ± 2.1 | -7.2 ± 0.7 | 4.43 ± 0.07 | 3.85 ± 0.18 | 3.87 ± 2.77 | 4.94 ± 2.79 | 1.12 ± 0.08 | 0.47 ± 0.12 | 0.51 ± 0.09 | -1.5 ± 2.1 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.5 ± 0.3 | 105 ± 0 | 74.1 ± 0.2 | 77.4 ± 0.5 | 118.0 ± 7.4 | 2.4 ± 0.3 | 4.52 ± 0.25 | 3.67 ± 0.46 | 11.98 ± 17.19 | 13.44 ± 17.01 | 0.88 ± 0.04 | 0.17 ± 0.16 | 16.63 ± 0.01 | -1.5 ± 1.2 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.6 ± 0.7 | 101 ± 1 | 39.8 ± 0.7 | 42.7 ± 0.3 | 84.2 ± 2.3 | 18.1 ± 0.8 | 4.42 ± 0.06 | 3.44 ± 0.17 | 4.87 ± 2.89 | 4.68 ± 3.18 | 0.98 ± 0.03 | 1.14 ± 0.56 | 31.65 ± 0.03 | 0.8 ± 0.6 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.5 ± 0.2 | 120.2 ± 0.2 | 149.5 ± 0.3 | 1.4 ± 1.5 | 5.20 ± 0.01 | 4.36 ± 0.07 | 1.42 ± 0.39 | 1.49 ± 0.35 | 1.08 ± 0.03 | 0.30 ± 0.07 | 0.24 ± 0.01 | 1.1 ± 1.2 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.8 ± 0.5 | 90.2 ± 0.1 | 138.4 ± 0.3 | 2.3 ± 2.4 | 5.19 ± 0.00 | 4.32 ± 0.03 | 1.21 ± 0.17 | 1.06 ± 0.13 | 0.88 ± 0.01 | 0.55 ± 0.44 | 16.67 ± 0.04 | 2.9 ± 0.6 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.1 ± 0.1 | 102 ± 0 | 51.6 ± 0.8 | 54.2 ± 0.2 | 102.2 ± 0.5 | 18.4 ± 3.1 | 5.21 ± 0.03 | 4.31 ± 0.08 | 1.97 ± 0.50 | 1.36 ± 0.51 | 1.02 ± 0.05 | 1.05 ± 0.92 | 31.66 ± 0.04 | 2.9 ± 2.3 |

Peak joint speed / torque in % of the servo limit (4.13 rad/s, 3.37 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 59% | 78% | 100% | 101% | 100% | 99% |
| tripod_r20_mu080_s20 | 57% | 72% | 100% | 101% | 100% | 99% |
| tripod_r35_mu080_s20 | 59% | 68% | 84% | 57% | 100% | 86% |
| ripple_flat_mu080_s20 | 51% | 68% | 91% | 101% | 101% | 101% |
| ripple_r20_mu080_s20 | 65% | 71% | 100% | 69% | 100% | 100% |
| ripple_r35_mu080_s20 | 53% | 74% | 93% | 67% | 100% | 100% |
| wave_flat_mu080_s20 | 55% | 77% | 100% | 100% | 100% | 100% |
| wave_r20_mu080_s20 | 59% | 72% | 100% | 78% | 100% | 100% |
| wave_r35_mu080_s20 | 61% | 82% | 100% | 79% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 45% | 70% | 60% | 0.3% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 67% | 74% | 0.1% | 0.2% |
| tripod_r35_mu080_s20 | 32% | 72% | 61% | 0.0% | 0.0% |
| ripple_flat_mu080_s20 | 28% | 100% | 89% | 10.1% | 1.2% |
| ripple_r20_mu080_s20 | 21% | 75% | 69% | 0.1% | 0.1% |
| ripple_r35_mu080_s20 | 33% | 51% | 54% | 0.1% | 0.1% |
| wave_flat_mu080_s20 | 30% | 99% | 91% | 6.1% | 2.6% |
| wave_r20_mu080_s20 | 23% | 84% | 78% | 0.2% | 0.0% |
| wave_r35_mu080_s20 | 38% | 62% | 59% | 0.0% | 0.0% |
