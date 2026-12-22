# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:59:31; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.000 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.6 ± 0.1 | 102 ± 0 | 73.6 ± 0.8 | 77.5 ± 1.1 | 120.1 ± 11.0 | 68.2 ± 1.3 | 3.80 ± 0.31 | 3.36 ± 0.41 | 11.12 ± 11.64 | 10.25 ± 11.91 | 1.08 ± 0.06 | 0.13 ± 0.01 | 0.20 ± 0.05 | 1.1 ± 0.8 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.6 ± 0.7 | 100 ± 0 | 46.5 ± 0.6 | 50.2 ± 0.8 | 95.1 ± 1.5 | 43.7 ± 1.5 | 3.63 ± 0.04 | 3.21 ± 0.08 | 5.78 ± 0.09 | 3.02 ± 0.97 | 0.96 ± 0.01 | 0.51 ± 0.21 | 16.66 ± 0.03 | 1.5 ± 2.8 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 130.1 ± 1.5 | 92 ± 1 | 16.1 ± 0.3 | 19.0 ± 0.4 | 58.8 ± 0.7 | 12.6 ± 0.7 | 3.61 ± 0.06 | 3.24 ± 0.09 | 10.19 ± 0.40 | 6.90 ± 0.62 | 0.95 ± 0.04 | 0.61 ± 0.28 | 31.65 ± 0.04 | 2.6 ± 1.9 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.8 ± 0.2 | 105 ± 0 | 103.4 ± 0.5 | 106.5 ± 0.1 | 124.4 ± 1.5 | -7.2 ± 0.2 | 4.41 ± 0.04 | 3.81 ± 0.14 | 3.09 ± 2.00 | 3.90 ± 2.18 | 1.18 ± 0.09 | 0.35 ± 0.03 | 0.54 ± 0.22 | -0.8 ± 1.5 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.5 ± 0.5 | 105 ± 1 | 74.1 ± 0.3 | 77.5 ± 0.5 | 116.7 ± 4.7 | 3.0 ± 1.5 | 4.46 ± 0.10 | 3.61 ± 0.23 | 6.52 ± 6.57 | 7.77 ± 6.57 | 0.90 ± 0.04 | 0.16 ± 0.02 | 16.64 ± 0.02 | -0.3 ± 0.9 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.3 ± 0.4 | 101 ± 1 | 39.9 ± 0.4 | 42.7 ± 0.4 | 83.4 ± 1.0 | 18.6 ± 0.1 | 4.41 ± 0.02 | 3.43 ± 0.04 | 4.50 ± 0.97 | 3.63 ± 0.73 | 0.99 ± 0.02 | 0.86 ± 0.44 | 31.64 ± 0.03 | 1.5 ± 1.7 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.4 ± 0.1 | 120.1 ± 0.1 | 149.4 ± 0.6 | 0.1 ± 0.5 | 5.20 ± 0.01 | 4.40 ± 0.06 | 1.51 ± 0.43 | 1.59 ± 0.41 | 1.11 ± 0.03 | 0.40 ± 0.09 | 0.39 ± 0.04 | 1.9 ± 1.8 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.6 ± 0.3 | 90.3 ± 0.2 | 138.2 ± 0.5 | 3.3 ± 2.8 | 5.19 ± 0.01 | 4.34 ± 0.06 | 1.18 ± 0.13 | 1.09 ± 0.08 | 0.90 ± 0.01 | 0.69 ± 0.31 | 16.69 ± 0.03 | 2.2 ± 2.2 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.2 ± 0.0 | 102 ± 0 | 51.6 ± 0.7 | 54.1 ± 0.1 | 101.3 ± 0.5 | 17.6 ± 0.8 | 5.19 ± 0.01 | 4.22 ± 0.04 | 1.59 ± 0.25 | 1.01 ± 0.22 | 1.02 ± 0.01 | 1.05 ± 0.75 | 31.67 ± 0.04 | 1.4 ± 2.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 66% | 68% | 100% | 101% | 100% | 99% |
| tripod_r20_mu080_s20 | 63% | 84% | 100% | 50% | 100% | 99% |
| tripod_r35_mu080_s20 | 57% | 72% | 100% | 98% | 100% | 99% |
| ripple_flat_mu080_s20 | 75% | 96% | 100% | 60% | 101% | 99% |
| ripple_r20_mu080_s20 | 62% | 84% | 100% | 50% | 94% | 99% |
| ripple_r35_mu080_s20 | 78% | 84% | 100% | 50% | 100% | 95% |
| wave_flat_mu080_s20 | 78% | 100% | 100% | 65% | 100% | 100% |
| wave_r20_mu080_s20 | 81% | 86% | 100% | 59% | 100% | 100% |
| wave_r35_mu080_s20 | 58% | 86% | 100% | 73% | 97% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 42% | 65% | 56% | 0.2% | 0.1% |
| tripod_r20_mu080_s20 | 22% | 63% | 69% | 0.1% | 0.2% |
| tripod_r35_mu080_s20 | 29% | 67% | 58% | 0.2% | 0.1% |
| ripple_flat_mu080_s20 | 27% | 100% | 86% | 9.2% | 0.2% |
| ripple_r20_mu080_s20 | 19% | 71% | 66% | 0.0% | 0.0% |
| ripple_r35_mu080_s20 | 31% | 47% | 49% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 30% | 97% | 85% | 3.9% | 1.1% |
| wave_r20_mu080_s20 | 22% | 78% | 73% | 0.0% | 0.0% |
| wave_r35_mu080_s20 | 35% | 55% | 54% | 0.0% | 0.0% |
