# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 20:03:58; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.6 ± 0.1 | 102 ± 0 | 73.6 ± 0.4 | 77.5 ± 1.6 | 115.0 ± 3.8 | 67.5 ± 0.6 | 3.67 ± 0.10 | 3.20 ± 0.07 | 4.82 ± 1.38 | 3.70 ± 1.52 | 1.03 ± 0.01 | 0.11 ± 0.01 | 0.17 ± 0.04 | -0.4 ± 0.9 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 142.1 ± 0.2 | 101 ± 0 | 47.0 ± 0.2 | 50.1 ± 0.9 | 94.2 ± 1.9 | 43.0 ± 0.9 | 3.59 ± 0.03 | 3.17 ± 0.04 | 5.19 ± 0.45 | 2.00 ± 0.37 | 0.94 ± 0.01 | 0.46 ± 0.19 | 16.65 ± 0.03 | -0.8 ± 1.1 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 127.2 ± 3.6 | 90 ± 3 | 16.5 ± 0.4 | 19.9 ± 0.4 | 58.3 ± 0.7 | 13.2 ± 0.2 | 3.57 ± 0.03 | 3.17 ± 0.07 | 9.85 ± 1.21 | 6.51 ± 1.14 | 0.95 ± 0.04 | 0.60 ± 0.34 | 31.65 ± 0.03 | 0.2 ± 4.2 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.8 ± 0.2 | 105 ± 0 | 103.3 ± 0.6 | 106.0 ± 0.6 | 123.6 ± 0.6 | -7.1 ± 0.5 | 4.40 ± 0.02 | 3.73 ± 0.04 | 2.53 ± 0.60 | 3.49 ± 0.67 | 1.09 ± 0.06 | 0.40 ± 0.11 | 0.62 ± 0.12 | -0.9 ± 1.3 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.6 ± 0.3 | 105 ± 0 | 74.0 ± 0.2 | 77.3 ± 0.5 | 114.9 ± 0.8 | 2.1 ± 1.7 | 4.40 ± 0.03 | 3.45 ± 0.06 | 3.21 ± 1.42 | 4.37 ± 1.38 | 0.87 ± 0.02 | 0.28 ± 0.14 | 16.64 ± 0.02 | -1.6 ± 0.4 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.9 ± 0.3 | 101 ± 0 | 39.5 ± 0.6 | 43.1 ± 0.3 | 83.2 ± 1.9 | 19.2 ± 0.3 | 4.38 ± 0.02 | 3.34 ± 0.02 | 3.61 ± 0.06 | 3.09 ± 0.07 | 0.97 ± 0.01 | 1.23 ± 0.53 | 31.66 ± 0.01 | 0.7 ± 0.8 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.8 ± 0.1 | 120.4 ± 0.1 | 149.6 ± 0.4 | 0.8 ± 0.1 | 5.20 ± 0.00 | 4.35 ± 0.05 | 1.19 ± 0.08 | 1.26 ± 0.11 | 1.06 ± 0.03 | 0.35 ± 0.07 | 0.38 ± 0.07 | -0.9 ± 0.9 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.3 ± 0.4 | 90.3 ± 0.3 | 138.6 ± 0.6 | 1.7 ± 3.6 | 5.20 ± 0.01 | 4.37 ± 0.08 | 1.44 ± 0.42 | 1.39 ± 0.42 | 0.89 ± 0.00 | 0.96 ± 0.50 | 16.70 ± 0.02 | 2.3 ± 0.6 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.1 ± 0.2 | 102 ± 1 | 51.6 ± 0.8 | 54.1 ± 0.2 | 101.4 ± 0.3 | 17.1 ± 1.8 | 5.19 ± 0.02 | 4.24 ± 0.14 | 1.57 ± 0.53 | 0.96 ± 0.41 | 1.00 ± 0.01 | 1.01 ± 0.90 | 31.66 ± 0.05 | 2.8 ± 2.6 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.37 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 66% | 75% | 100% | 74% | 100% | 99% |
| tripod_r20_mu080_s20 | 56% | 74% | 97% | 54% | 89% | 99% |
| tripod_r35_mu080_s20 | 74% | 83% | 100% | 68% | 100% | 99% |
| ripple_flat_mu080_s20 | 61% | 74% | 96% | 88% | 101% | 100% |
| ripple_r20_mu080_s20 | 62% | 85% | 100% | 59% | 100% | 99% |
| ripple_r35_mu080_s20 | 63% | 84% | 100% | 53% | 99% | 99% |
| wave_flat_mu080_s20 | 62% | 80% | 100% | 68% | 100% | 100% |
| wave_r20_mu080_s20 | 85% | 100% | 100% | 79% | 100% | 100% |
| wave_r35_mu080_s20 | 60% | 78% | 98% | 72% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 45% | 70% | 60% | 0.1% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 67% | 74% | 0.0% | 0.1% |
| tripod_r35_mu080_s20 | 32% | 72% | 61% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 30% | 100% | 89% | 9.7% | 1.1% |
| ripple_r20_mu080_s20 | 20% | 76% | 70% | 0.1% | 0.0% |
| ripple_r35_mu080_s20 | 33% | 50% | 53% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 32% | 99% | 88% | 5.7% | 2.1% |
| wave_r20_mu080_s20 | 24% | 83% | 77% | 0.3% | 0.0% |
| wave_r35_mu080_s20 | 38% | 59% | 59% | 0.0% | 0.0% |
