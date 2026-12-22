# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 21:09:29; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.5 ± 0.1 | 102 ± 0 | 69.3 ± 1.9 | 73.2 ± 2.0 | 112.7 ± 1.5 | -280.8 ± 35.6 | 3.64 ± 0.06 | 3.02 ± 0.05 | 3.31 ± 0.50 | 2.34 ± 0.35 | 1.01 ± 0.01 | 0.16 ± 0.08 | 0.20 ± 0.11 | 0.6 ± 1.1 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 140.4 ± 0.5 | 100 ± 0 | 38.9 ± 0.7 | 43.1 ± 0.7 | 88.5 ± 1.6 | -143.1 ± 172.7 | 3.64 ± 0.06 | 3.02 ± 0.05 | 4.34 ± 0.38 | 1.51 ± 0.43 | 0.93 ± 0.01 | 0.45 ± 0.17 | 16.66 ± 0.04 | 0.4 ± 1.1 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 115.6 ± 0.6 | 82 ± 0 | 8.5 ± 0.9 | 11.4 ± 0.5 | 50.7 ± 0.5 | -250.3 ± 76.6 | 3.57 ± 0.02 | 3.03 ± 0.03 | 11.85 ± 0.87 | 9.32 ± 0.65 | 1.01 ± 0.02 | 0.63 ± 0.43 | 31.64 ± 0.04 | -1.1 ± 4.8 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.8 ± 0.1 | 105 ± 0 | 96.4 ± 0.8 | 100.1 ± 0.4 | 122.7 ± 0.3 | -277.1 ± 11.8 | 4.39 ± 0.00 | 3.60 ± 0.05 | 1.87 ± 0.20 | 2.71 ± 0.38 | 1.09 ± 0.02 | 0.42 ± 0.11 | 0.57 ± 0.05 | -0.1 ± 1.3 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.5 ± 0.2 | 105 ± 0 | 65.3 ± 0.3 | 68.7 ± 0.4 | 111.5 ± 0.8 | -235.9 ± 65.4 | 4.39 ± 0.01 | 3.23 ± 0.08 | 1.80 ± 0.32 | 2.68 ± 0.48 | 0.84 ± 0.01 | 0.16 ± 0.08 | 16.64 ± 0.01 | 1.0 ± 2.4 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.6 ± 0.4 | 101 ± 0 | 31.7 ± 0.4 | 35.1 ± 0.3 | 73.9 ± 1.3 | -281.1 ± 22.9 | 4.38 ± 0.01 | 3.16 ± 0.04 | 2.38 ± 0.42 | 2.13 ± 0.24 | 0.97 ± 0.00 | 1.03 ± 0.63 | 31.64 ± 0.03 | 2.0 ± 0.9 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 111.6 ± 0.1 | 114.1 ± 0.1 | 149.1 ± 0.3 | -285.4 ± 29.7 | 5.19 ± 0.00 | 4.17 ± 0.07 | 0.83 ± 0.11 | 0.85 ± 0.11 | 1.05 ± 0.02 | 0.39 ± 0.06 | 0.33 ± 0.03 | 1.0 ± 1.9 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 78.8 ± 0.2 | 81.4 ± 0.1 | 133.9 ± 0.2 | -269.0 ± 32.9 | 5.19 ± 0.00 | 4.01 ± 0.03 | 0.81 ± 0.14 | 0.79 ± 0.11 | 0.87 ± 0.02 | 0.56 ± 0.05 | 16.69 ± 0.03 | 2.9 ± 0.5 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.3 ± 0.0 | 102 ± 0 | 43.4 ± 0.6 | 46.2 ± 0.2 | 92.8 ± 0.3 | -275.7 ± 35.9 | 5.19 ± 0.00 | 3.96 ± 0.01 | 1.01 ± 0.06 | 0.71 ± 0.02 | 0.98 ± 0.01 | 1.19 ± 0.75 | 31.67 ± 0.04 | 3.2 ± 2.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 68% | 73% | 100% | 101% | 101% | 99% |
| tripod_r20_mu080_s20 | 82% | 97% | 100% | 55% | 100% | 99% |
| tripod_r35_mu080_s20 | 67% | 87% | 100% | 79% | 101% | 99% |
| ripple_flat_mu080_s20 | 77% | 84% | 100% | 87% | 101% | 101% |
| ripple_r20_mu080_s20 | 61% | 82% | 100% | 81% | 99% | 100% |
| ripple_r35_mu080_s20 | 58% | 89% | 100% | 55% | 88% | 99% |
| wave_flat_mu080_s20 | 62% | 100% | 100% | 94% | 100% | 100% |
| wave_r20_mu080_s20 | 63% | 88% | 100% | 62% | 100% | 100% |
| wave_r35_mu080_s20 | 88% | 93% | 100% | 71% | 91% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 66% | 60% | 0.2% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 65% | 74% | 0.1% | 0.1% |
| tripod_r35_mu080_s20 | 37% | 73% | 62% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 40% | 100% | 87% | 8.7% | 1.0% |
| ripple_r20_mu080_s20 | 22% | 71% | 66% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 35% | 46% | 50% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 32% | 98% | 89% | 5.1% | 1.4% |
| wave_r20_mu080_s20 | 25% | 76% | 71% | 0.1% | 0.1% |
| wave_r35_mu080_s20 | 39% | 56% | 57% | 0.0% | 0.0% |
