# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:20:35; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.2 ± 0.4 | 102 ± 0 | 73.9 ± 1.2 | 77.2 ± 0.9 | 116.0 ± 4.4 | 68.4 ± 1.0 | 3.68 ± 0.11 | 3.28 ± 0.18 | 8.75 ± 5.41 | 7.65 ± 5.20 | 1.05 ± 0.03 | 0.12 ± 0.03 | 0.29 ± 0.08 | 0.7 ± 0.9 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.7 ± 0.7 | 100 ± 0 | 47.0 ± 0.7 | 50.5 ± 0.4 | 94.3 ± 2.2 | 43.1 ± 0.6 | 3.59 ± 0.06 | 3.13 ± 0.03 | 5.43 ± 0.41 | 1.99 ± 0.38 | 0.95 ± 0.01 | 0.50 ± 0.21 | 16.66 ± 0.03 | -0.5 ± 1.4 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 129.5 ± 3.1 | 92 ± 2 | 17.1 ± 0.7 | 20.2 ± 1.1 | 59.4 ± 2.2 | 13.3 ± 0.5 | 3.59 ± 0.07 | 3.19 ± 0.03 | 9.75 ± 0.90 | 6.23 ± 1.00 | 0.93 ± 0.03 | 0.57 ± 0.21 | 31.65 ± 0.04 | -2.2 ± 2.1 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 103.0 ± 0.6 | 105.9 ± 0.5 | 123.8 ± 0.5 | -6.8 ± 0.3 | 4.40 ± 0.01 | 3.73 ± 0.05 | 2.13 ± 0.08 | 3.09 ± 0.06 | 1.08 ± 0.01 | 0.49 ± 0.08 | 0.76 ± 0.24 | 2.2 ± 1.8 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.6 ± 0.2 | 105 ± 0 | 74.1 ± 0.3 | 77.0 ± 0.3 | 113.7 ± 0.3 | 3.2 ± 1.5 | 4.39 ± 0.02 | 3.51 ± 0.13 | 2.64 ± 0.49 | 4.12 ± 0.74 | 0.86 ± 0.01 | 0.08 ± 0.01 | 16.63 ± 0.01 | 2.0 ± 0.9 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.6 ± 1.1 | 101 ± 1 | 39.9 ± 0.4 | 43.0 ± 0.2 | 82.4 ± 1.7 | 19.5 ± 0.3 | 4.40 ± 0.04 | 3.35 ± 0.13 | 4.81 ± 2.65 | 4.42 ± 2.50 | 0.98 ± 0.05 | 0.84 ± 0.75 | 31.64 ± 0.03 | 2.8 ± 1.1 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.6 ± 0.4 | 120.3 ± 0.3 | 150.9 ± 1.5 | 1.7 ± 0.5 | 5.22 ± 0.02 | 4.44 ± 0.10 | 2.20 ± 1.12 | 2.20 ± 1.13 | 1.09 ± 0.02 | 0.24 ± 0.02 | 0.26 ± 0.05 | 2.2 ± 0.6 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.4 ± 0.3 | 90.2 ± 0.1 | 138.6 ± 0.6 | 3.7 ± 1.4 | 5.19 ± 0.01 | 4.33 ± 0.09 | 1.53 ± 0.43 | 1.42 ± 0.43 | 0.87 ± 0.01 | 0.66 ± 0.38 | 16.70 ± 0.03 | 2.9 ± 0.5 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.0 ± 0.1 | 101 ± 0 | 51.6 ± 0.7 | 54.3 ± 0.3 | 101.3 ± 0.4 | 18.9 ± 3.6 | 5.21 ± 0.03 | 4.31 ± 0.19 | 2.20 ± 1.17 | 1.55 ± 1.06 | 1.02 ± 0.03 | 0.97 ± 0.83 | 31.66 ± 0.03 | 2.3 ± 0.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 99% | 100% | 100% | 74% | 100% | 89% |
| tripod_r20_mu080_s20 | 61% | 71% | 100% | 101% | 101% | 99% |
| tripod_r35_mu080_s20 | 63% | 81% | 100% | 86% | 101% | 99% |
| ripple_flat_mu080_s20 | 63% | 80% | 100% | 87% | 101% | 101% |
| ripple_r20_mu080_s20 | 67% | 80% | 100% | 55% | 100% | 100% |
| ripple_r35_mu080_s20 | 78% | 92% | 100% | 49% | 99% | 94% |
| wave_flat_mu080_s20 | 70% | 87% | 100% | 100% | 100% | 100% |
| wave_r20_mu080_s20 | 65% | 94% | 100% | 70% | 100% | 100% |
| wave_r35_mu080_s20 | 69% | 85% | 100% | 87% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 72% | 61% | 0.1% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 69% | 76% | 0.2% | 0.0% |
| tripod_r35_mu080_s20 | 33% | 74% | 63% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 36% | 100% | 92% | 8.2% | 2.3% |
| ripple_r20_mu080_s20 | 21% | 79% | 73% | 0.1% | 0.1% |
| ripple_r35_mu080_s20 | 34% | 51% | 55% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 31% | 99% | 90% | 5.9% | 3.0% |
| wave_r20_mu080_s20 | 24% | 85% | 79% | 0.5% | 0.0% |
| wave_r35_mu080_s20 | 39% | 63% | 60% | 0.1% | 0.0% |
