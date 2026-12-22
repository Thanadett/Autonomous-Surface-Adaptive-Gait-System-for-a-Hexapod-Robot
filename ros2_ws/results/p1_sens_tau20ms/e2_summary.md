# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:42:11; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.7 ± 0.1 | 103 ± 0 | 73.5 ± 0.4 | 76.4 ± 0.5 | 115.1 ± 3.3 | 67.6 ± 0.6 | 3.67 ± 0.11 | 3.24 ± 0.11 | 5.23 ± 1.32 | 4.31 ± 1.67 | 1.04 ± 0.01 | 0.15 ± 0.07 | 0.26 ± 0.04 | 1.0 ± 2.0 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 140.2 ± 3.0 | 99 ± 2 | 47.1 ± 0.6 | 50.5 ± 1.2 | 96.4 ± 5.0 | 42.9 ± 1.2 | 3.67 ± 0.15 | 3.30 ± 0.19 | 10.06 ± 7.73 | 7.30 ± 7.97 | 0.98 ± 0.06 | 0.54 ± 0.19 | 16.65 ± 0.04 | 0.5 ± 2.6 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 125.7 ± 5.2 | 89 ± 4 | 16.2 ± 0.5 | 19.7 ± 0.3 | 59.4 ± 1.5 | 3.7 ± 15.4 | 3.61 ± 0.05 | 3.13 ± 0.03 | 11.31 ± 2.54 | 7.81 ± 2.56 | 0.96 ± 0.05 | 0.56 ± 0.23 | 31.64 ± 0.02 | -2.3 ± 2.0 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.2 | 105 ± 0 | 102.8 ± 0.6 | 106.0 ± 0.3 | 124.3 ± 0.6 | -6.7 ± 0.2 | 4.44 ± 0.05 | 3.99 ± 0.16 | 4.18 ± 1.76 | 5.19 ± 1.78 | 1.02 ± 0.04 | 0.47 ± 0.05 | 0.59 ± 0.17 | 1.2 ± 2.5 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.3 ± 0.2 | 104 ± 0 | 74.3 ± 0.1 | 77.1 ± 0.2 | 114.2 ± 0.7 | 2.6 ± 2.3 | 4.41 ± 0.02 | 3.69 ± 0.06 | 2.81 ± 1.03 | 3.67 ± 1.18 | 0.87 ± 0.00 | 0.13 ± 0.04 | 16.65 ± 0.01 | 0.7 ± 1.6 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 77.7 ± 2.1 | 99 ± 3 | 39.8 ± 0.1 | 42.9 ± 0.2 | 82.7 ± 2.3 | 19.1 ± 1.8 | 4.40 ± 0.02 | 3.64 ± 0.05 | 4.07 ± 1.08 | 2.82 ± 0.62 | 0.98 ± 0.02 | 1.03 ± 0.39 | 31.65 ± 0.01 | 2.8 ± 1.2 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.0 ± 0.1 | 104 ± 0 | 117.7 ± 0.2 | 120.2 ± 0.2 | 150.7 ± 1.0 | 0.6 ± 0.3 | 5.22 ± 0.02 | 4.65 ± 0.08 | 1.88 ± 0.32 | 1.78 ± 0.33 | 0.99 ± 0.02 | 0.22 ± 0.04 | 0.24 ± 0.06 | -0.5 ± 2.2 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.6 ± 0.0 | 103 ± 0 | 87.1 ± 1.0 | 90.3 ± 0.1 | 139.6 ± 1.9 | 2.4 ± 1.6 | 5.23 ± 0.05 | 4.58 ± 0.12 | 2.73 ± 2.28 | 2.39 ± 2.21 | 0.89 ± 0.06 | 1.28 ± 1.00 | 16.71 ± 0.08 | 2.8 ± 0.5 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 33.7 ± 0.2 | 100 ± 1 | 51.7 ± 0.6 | 54.2 ± 0.2 | 101.7 ± 0.4 | 18.4 ± 2.0 | 5.22 ± 0.02 | 4.48 ± 0.06 | 2.33 ± 1.19 | 1.56 ± 1.14 | 1.02 ± 0.03 | 1.04 ± 0.78 | 31.66 ± 0.03 | 2.7 ± 1.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 65% | 79% | 100% | 75% | 100% | 99% |
| tripod_r20_mu080_s20 | 90% | 100% | 100% | 55% | 93% | 83% |
| tripod_r35_mu080_s20 | 99% | 100% | 100% | 70% | 100% | 99% |
| ripple_flat_mu080_s20 | 99% | 100% | 100% | 81% | 101% | 101% |
| ripple_r20_mu080_s20 | 59% | 89% | 100% | 71% | 100% | 100% |
| ripple_r35_mu080_s20 | 88% | 100% | 100% | 67% | 100% | 99% |
| wave_flat_mu080_s20 | 97% | 100% | 100% | 91% | 100% | 100% |
| wave_r20_mu080_s20 | 83% | 100% | 100% | 83% | 100% | 100% |
| wave_r35_mu080_s20 | 77% | 97% | 100% | 63% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 72% | 61% | 0.3% | 0.1% |
| tripod_r20_mu080_s20 | 25% | 68% | 75% | 0.0% | 0.0% |
| tripod_r35_mu080_s20 | 33% | 74% | 63% | 0.0% | 0.1% |
| ripple_flat_mu080_s20 | 41% | 100% | 87% | 8.2% | 0.5% |
| ripple_r20_mu080_s20 | 21% | 81% | 77% | 0.3% | 0.2% |
| ripple_r35_mu080_s20 | 35% | 54% | 57% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 30% | 100% | 89% | 8.2% | 2.3% |
| wave_r20_mu080_s20 | 25% | 85% | 79% | 1.1% | 0.1% |
| wave_r35_mu080_s20 | 42% | 67% | 62% | 0.0% | 0.1% |
