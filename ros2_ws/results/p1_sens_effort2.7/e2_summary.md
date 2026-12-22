# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 20:20:47; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.7 ± 0.2 | 103 ± 0 | 73.6 ± 0.7 | 77.3 ± 0.2 | 113.9 ± 2.4 | 67.7 ± 0.7 | 3.63 ± 0.08 | 3.10 ± 0.01 | 4.46 ± 0.38 | 3.03 ± 0.80 | 1.02 ± 0.00 | 0.17 ± 0.14 | 0.27 ± 0.08 | 0.1 ± 1.3 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 142.6 ± 0.1 | 101 ± 0 | 47.1 ± 0.6 | 50.8 ± 0.3 | 93.3 ± 1.7 | 43.6 ± 0.8 | 3.55 ± 0.03 | 3.13 ± 0.05 | 4.89 ± 0.15 | 1.89 ± 0.24 | 0.94 ± 0.01 | 0.56 ± 0.21 | 16.65 ± 0.03 | 0.1 ± 2.3 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 130.4 ± 5.0 | 92 ± 4 | 16.2 ± 0.3 | 19.5 ± 0.3 | 60.4 ± 4.6 | 12.8 ± 0.6 | 3.66 ± 0.18 | 3.23 ± 0.20 | 12.50 ± 6.70 | 9.13 ± 7.30 | 0.94 ± 0.11 | 0.64 ± 0.37 | 31.65 ± 0.02 | -1.3 ± 4.5 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.4 ± 0.2 | 105 ± 0 | 102.6 ± 0.2 | 105.8 ± 0.3 | 123.4 ± 0.4 | -6.7 ± 0.1 | 4.39 ± 0.03 | 3.73 ± 0.11 | 2.75 ± 1.04 | 3.74 ± 0.84 | 0.97 ± 0.03 | 0.64 ± 0.16 | 0.65 ± 0.04 | 0.8 ± 1.7 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.9 ± 0.1 | 105 ± 0 | 73.8 ± 0.2 | 76.8 ± 0.4 | 113.7 ± 0.5 | 3.5 ± 0.6 | 4.39 ± 0.01 | 3.40 ± 0.06 | 2.11 ± 0.20 | 3.69 ± 0.12 | 0.85 ± 0.01 | 0.28 ± 0.09 | 16.68 ± 0.04 | 0.6 ± 1.4 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 80.9 ± 0.4 | 103 ± 1 | 39.8 ± 0.1 | 42.6 ± 0.3 | 82.9 ± 0.8 | 18.2 ± 1.0 | 4.39 ± 0.01 | 3.27 ± 0.03 | 3.15 ± 0.32 | 2.91 ± 0.16 | 0.96 ± 0.00 | 0.97 ± 0.34 | 31.64 ± 0.02 | 1.9 ± 1.5 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.9 ± 0.2 | 120.3 ± 0.2 | 148.8 ± 0.6 | 1.4 ± 1.3 | 5.19 ± 0.01 | 4.24 ± 0.04 | 1.28 ± 0.04 | 1.36 ± 0.09 | 0.97 ± 0.01 | 0.47 ± 0.05 | 0.41 ± 0.07 | 0.9 ± 1.6 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.5 ± 0.7 | 90.2 ± 0.1 | 138.2 ± 0.3 | 1.9 ± 2.4 | 5.19 ± 0.01 | 4.30 ± 0.02 | 1.14 ± 0.07 | 1.04 ± 0.05 | 0.87 ± 0.01 | 0.69 ± 0.83 | 16.69 ± 0.05 | 2.3 ± 1.6 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.5 ± 0.0 | 103 ± 0 | 51.6 ± 0.7 | 54.1 ± 0.1 | 101.3 ± 0.1 | 16.7 ± 1.6 | 5.19 ± 0.00 | 4.08 ± 0.03 | 1.19 ± 0.04 | 0.82 ± 0.06 | 0.97 ± 0.01 | 1.05 ± 0.84 | 31.67 ± 0.05 | 2.0 ± 2.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 2.7 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 52% | 68% | 94% | 95% | 101% | 99% |
| tripod_r20_mu080_s20 | 60% | 63% | 96% | 60% | 100% | 99% |
| tripod_r35_mu080_s20 | 100% | 100% | 100% | 74% | 101% | 99% |
| ripple_flat_mu080_s20 | 64% | 72% | 97% | 101% | 101% | 101% |
| ripple_r20_mu080_s20 | 58% | 61% | 85% | 87% | 100% | 100% |
| ripple_r35_mu080_s20 | 62% | 83% | 100% | 90% | 100% | 100% |
| wave_flat_mu080_s20 | 47% | 86% | 100% | 100% | 100% | 100% |
| wave_r20_mu080_s20 | 45% | 61% | 85% | 85% | 100% | 100% |
| wave_r35_mu080_s20 | 44% | 62% | 85% | 100% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 56% | 88% | 75% | 1.0% | 0.0% |
| tripod_r20_mu080_s20 | 30% | 84% | 93% | 0.2% | 1.7% |
| tripod_r35_mu080_s20 | 39% | 90% | 77% | 1.5% | 0.1% |
| ripple_flat_mu080_s20 | 49% | 96% | 99% | 4.1% | 5.4% |
| ripple_r20_mu080_s20 | 26% | 95% | 91% | 4.5% | 1.3% |
| ripple_r35_mu080_s20 | 41% | 63% | 67% | 0.3% | 0.1% |
| wave_flat_mu080_s20 | 39% | 99% | 100% | 5.7% | 8.1% |
| wave_r20_mu080_s20 | 31% | 89% | 91% | 2.6% | 3.0% |
| wave_r35_mu080_s20 | 47% | 72% | 70% | 0.6% | 0.2% |
