# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:42:20; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.800 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.8 ± 0.2 | 103 ± 0 | 73.8 ± 0.6 | 77.1 ± 1.0 | 114.9 ± 1.5 | 67.5 ± 0.3 | 3.66 ± 0.04 | 3.13 ± 0.03 | 4.62 ± 0.36 | 3.65 ± 0.28 | 1.03 ± 0.01 | 0.12 ± 0.03 | 0.24 ± 0.09 | -1.4 ± 0.7 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.4 ± 0.3 | 100 ± 0 | 47.1 ± 0.9 | 51.1 ± 0.6 | 96.8 ± 1.0 | 42.7 ± 0.4 | 3.68 ± 0.04 | 3.21 ± 0.13 | 5.34 ± 0.57 | 2.60 ± 1.01 | 0.94 ± 0.01 | 0.48 ± 0.21 | 16.65 ± 0.04 | -0.9 ± 1.0 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 126.1 ± 1.4 | 89 ± 1 | 16.6 ± 0.8 | 19.7 ± 0.1 | 60.0 ± 1.6 | 13.2 ± 0.9 | 3.66 ± 0.11 | 3.30 ± 0.21 | 10.99 ± 1.32 | 8.22 ± 2.36 | 0.98 ± 0.07 | 0.62 ± 0.27 | 31.64 ± 0.02 | -0.1 ± 2.1 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 103.4 ± 0.1 | 105.9 ± 0.5 | 123.4 ± 0.1 | -6.3 ± 0.5 | 4.39 ± 0.00 | 3.69 ± 0.03 | 2.09 ± 0.14 | 3.28 ± 0.38 | 1.01 ± 0.03 | 0.47 ± 0.06 | 0.65 ± 0.07 | 0.2 ± 0.7 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.5 ± 0.2 | 105 ± 0 | 73.8 ± 0.2 | 77.2 ± 0.4 | 115.1 ± 2.1 | 3.0 ± 0.5 | 4.40 ± 0.06 | 3.50 ± 0.16 | 4.03 ± 2.93 | 5.00 ± 2.88 | 0.85 ± 0.02 | 0.24 ± 0.11 | 16.64 ± 0.00 | -1.8 ± 0.3 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 80.0 ± 0.3 | 102 ± 0 | 39.3 ± 0.5 | 42.4 ± 0.3 | 83.3 ± 1.1 | 17.7 ± 1.4 | 4.39 ± 0.00 | 3.33 ± 0.02 | 3.17 ± 0.14 | 2.81 ± 0.16 | 0.95 ± 0.01 | 1.34 ± 0.72 | 31.66 ± 0.03 | 0.9 ± 0.6 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.8 ± 0.1 | 120.5 ± 0.2 | 149.4 ± 0.6 | 1.5 ± 1.7 | 5.20 ± 0.01 | 4.39 ± 0.05 | 1.51 ± 0.30 | 1.60 ± 0.31 | 1.04 ± 0.03 | 0.30 ± 0.02 | 0.33 ± 0.00 | -0.4 ± 0.5 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.5 ± 0.1 | 90.3 ± 0.1 | 138.7 ± 0.3 | 4.1 ± 1.7 | 5.20 ± 0.01 | 4.31 ± 0.04 | 1.33 ± 0.17 | 1.17 ± 0.22 | 0.85 ± 0.01 | 0.69 ± 0.16 | 16.69 ± 0.01 | 2.4 ± 0.4 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.1 ± 0.1 | 102 ± 0 | 51.5 ± 0.8 | 54.2 ± 0.2 | 101.5 ± 0.5 | 16.8 ± 1.5 | 5.19 ± 0.01 | 4.25 ± 0.02 | 1.59 ± 0.43 | 1.05 ± 0.45 | 0.99 ± 0.03 | 1.10 ± 0.93 | 31.66 ± 0.04 | 3.1 ± 0.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 65% | 86% | 100% | 101% | 101% | 99% |
| tripod_r20_mu080_s20 | 64% | 76% | 100% | 65% | 100% | 99% |
| tripod_r35_mu080_s20 | 86% | 100% | 100% | 85% | 101% | 99% |
| ripple_flat_mu080_s20 | 63% | 82% | 100% | 78% | 101% | 101% |
| ripple_r20_mu080_s20 | 76% | 91% | 100% | 95% | 100% | 100% |
| ripple_r35_mu080_s20 | 64% | 73% | 100% | 74% | 100% | 99% |
| wave_flat_mu080_s20 | 68% | 84% | 100% | 77% | 100% | 100% |
| wave_r20_mu080_s20 | 57% | 95% | 100% | 81% | 100% | 100% |
| wave_r35_mu080_s20 | 87% | 83% | 100% | 98% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 50% | 79% | 67% | 0.3% | 0.1% |
| tripod_r20_mu080_s20 | 26% | 76% | 84% | 0.3% | 0.3% |
| tripod_r35_mu080_s20 | 38% | 81% | 69% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 40% | 100% | 95% | 7.0% | 3.6% |
| ripple_r20_mu080_s20 | 23% | 87% | 78% | 0.4% | 0.1% |
| ripple_r35_mu080_s20 | 38% | 57% | 60% | 0.1% | 0.1% |
| wave_flat_mu080_s20 | 36% | 99% | 95% | 6.1% | 3.5% |
| wave_r20_mu080_s20 | 27% | 94% | 86% | 2.9% | 0.1% |
| wave_r35_mu080_s20 | 42% | 67% | 65% | 0.2% | 0.0% |
