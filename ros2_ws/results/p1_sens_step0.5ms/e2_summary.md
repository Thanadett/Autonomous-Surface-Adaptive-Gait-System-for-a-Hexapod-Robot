# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:20:47; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.8 ± 0.2 | 103 ± 0 | 73.9 ± 0.6 | 77.0 ± 0.3 | 115.0 ± 0.4 | 67.4 ± 0.5 | 3.68 ± 0.01 | 3.11 ± 0.01 | 3.87 ± 0.28 | 2.75 ± 0.36 | 1.02 ± 0.00 | 0.14 ± 0.04 | 0.33 ± 0.10 | 0.0 ± 2.0 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 142.7 ± 0.1 | 101 ± 0 | 47.1 ± 0.8 | 50.3 ± 0.8 | 94.3 ± 1.5 | 42.9 ± 0.2 | 3.55 ± 0.04 | 3.10 ± 0.01 | 5.11 ± 0.07 | 1.58 ± 0.18 | 0.94 ± 0.01 | 0.50 ± 0.28 | 16.65 ± 0.04 | -0.5 ± 2.1 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 132.6 ± 0.6 | 94 ± 0 | 16.8 ± 0.6 | 19.8 ± 0.4 | 59.2 ± 0.6 | 12.8 ± 0.6 | 3.58 ± 0.00 | 3.12 ± 0.01 | 8.88 ± 0.72 | 5.11 ± 0.43 | 0.90 ± 0.01 | 0.52 ± 0.15 | 31.63 ± 0.02 | -1.1 ± 2.9 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 83.0 ± 0.2 | 105 ± 0 | 103.7 ± 0.3 | 105.8 ± 0.0 | 123.3 ± 0.3 | -6.8 ± 0.3 | 4.38 ± 0.01 | 3.59 ± 0.02 | 1.91 ± 0.16 | 2.96 ± 0.10 | 1.16 ± 0.01 | 0.43 ± 0.11 | 0.77 ± 0.05 | 1.2 ± 0.8 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.9 ± 0.1 | 105 ± 0 | 74.0 ± 0.1 | 76.8 ± 0.2 | 113.1 ± 0.8 | 2.6 ± 0.3 | 4.38 ± 0.01 | 3.24 ± 0.01 | 2.02 ± 0.09 | 3.68 ± 0.21 | 0.88 ± 0.01 | 0.11 ± 0.07 | 16.64 ± 0.01 | 1.1 ± 2.8 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 81.2 ± 0.1 | 103 ± 0 | 40.1 ± 0.5 | 42.6 ± 0.3 | 81.7 ± 1.0 | 18.5 ± 0.5 | 4.38 ± 0.00 | 3.12 ± 0.01 | 2.81 ± 0.06 | 3.23 ± 0.11 | 0.96 ± 0.01 | 0.92 ± 0.16 | 31.65 ± 0.01 | 2.3 ± 2.8 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.3 ± 0.0 | 105 ± 0 | 117.7 ± 0.2 | 120.3 ± 0.2 | 149.4 ± 0.4 | 0.5 ± 0.2 | 5.19 ± 0.01 | 4.02 ± 0.04 | 1.35 ± 0.01 | 1.69 ± 0.10 | 1.14 ± 0.02 | 0.55 ± 0.03 | 0.43 ± 0.06 | 2.5 ± 2.5 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 87.7 ± 0.3 | 90.3 ± 0.1 | 138.7 ± 0.2 | 2.9 ± 2.7 | 5.19 ± 0.00 | 3.82 ± 0.02 | 1.35 ± 0.04 | 1.72 ± 0.13 | 0.91 ± 0.01 | 0.57 ± 0.34 | 16.67 ± 0.03 | 3.3 ± 0.1 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.8 ± 0.0 | 104 ± 0 | 51.5 ± 0.7 | 54.0 ± 0.3 | 101.0 ± 0.3 | 18.3 ± 2.8 | 5.19 ± 0.00 | 3.74 ± 0.03 | 1.52 ± 0.07 | 1.53 ± 0.11 | 0.99 ± 0.00 | 1.13 ± 0.88 | 31.67 ± 0.04 | 2.4 ± 3.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 48% | 62% | 86% | 101% | 100% | 89% |
| tripod_r20_mu080_s20 | 46% | 61% | 82% | 58% | 98% | 99% |
| tripod_r35_mu080_s20 | 57% | 58% | 83% | 61% | 101% | 99% |
| ripple_flat_mu080_s20 | 46% | 61% | 80% | 91% | 101% | 101% |
| ripple_r20_mu080_s20 | 61% | 75% | 100% | 47% | 100% | 99% |
| ripple_r35_mu080_s20 | 48% | 62% | 86% | 57% | 100% | 90% |
| wave_flat_mu080_s20 | 49% | 83% | 100% | 75% | 100% | 100% |
| wave_r20_mu080_s20 | 58% | 84% | 100% | 100% | 100% | 100% |
| wave_r35_mu080_s20 | 46% | 63% | 85% | 61% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 72% | 61% | 0.4% | 0.0% |
| tripod_r20_mu080_s20 | 24% | 69% | 76% | 0.0% | 0.2% |
| tripod_r35_mu080_s20 | 32% | 74% | 63% | 0.2% | 0.0% |
| ripple_flat_mu080_s20 | 28% | 100% | 97% | 7.5% | 3.9% |
| ripple_r20_mu080_s20 | 21% | 80% | 77% | 0.1% | 0.1% |
| ripple_r35_mu080_s20 | 34% | 52% | 54% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 32% | 96% | 94% | 4.2% | 3.8% |
| wave_r20_mu080_s20 | 23% | 85% | 82% | 0.1% | 0.0% |
| wave_r35_mu080_s20 | 33% | 57% | 55% | 0.0% | 0.0% |
