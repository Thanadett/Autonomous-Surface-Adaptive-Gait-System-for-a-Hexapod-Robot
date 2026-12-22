# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 20:02:43; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.5 ± 0.1 | 102 ± 0 | 41.4 ± 0.2 | 44.9 ± 0.4 | 97.7 ± 3.4 | 9.7 ± 47.4 | 3.78 ± 0.14 | 3.29 ± 0.21 | 8.98 ± 7.06 | 8.31 ± 7.41 | 0.96 ± 0.02 | 0.12 ± 0.07 | 0.17 ± 0.07 | 0.3 ± 2.4 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.1 ± 1.4 | 100 ± 1 | 12.8 ± 0.8 | 16.0 ± 0.4 | 63.1 ± 0.6 | -25.5 ± 6.5 | 3.70 ± 0.08 | 3.24 ± 0.17 | 6.78 ± 2.59 | 5.29 ± 2.38 | 0.86 ± 0.00 | 0.63 ± 0.16 | 16.67 ± 0.05 | 1.0 ± 4.6 |
| tripod_r35_mu080_s20 | 141 | 0/3 (0%) | 3 (pitch, roll) | -190.5 ± 42.1 | -135 ± 30 | -27.5 ± 11.1 | -17.0 ± 11.0 | 40.4 ± 6.3 | -230.1 ± 33.1 | 4.19 ± 0.04 | 2.20 ± 0.15 | 65.17 ± 24.53 | 66.45 ± 24.23 | 1.36 ± 0.34 | 10.34 ± 1.23 | 45.14 ± 1.77 | 48.3 ± 34.5 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 83.0 ± 0.3 | 105 ± 0 | 69.8 ± 0.2 | 73.2 ± 0.3 | 119.7 ± 3.7 | 8.4 ± 1.7 | 4.47 ± 0.07 | 3.64 ± 0.22 | 5.57 ± 4.30 | 6.93 ± 4.32 | 1.10 ± 0.02 | 0.19 ± 0.05 | 0.28 ± 0.07 | -1.7 ± 1.1 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.6 ± 0.0 | 105 ± 0 | 38.9 ± 0.2 | 42.2 ± 0.4 | 87.4 ± 0.1 | 24.5 ± 0.5 | 4.40 ± 0.01 | 3.35 ± 0.10 | 3.07 ± 1.39 | 4.32 ± 1.43 | 0.82 ± 0.01 | 0.21 ± 0.08 | 16.63 ± 0.00 | -1.1 ± 1.0 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 67.2 ± 1.0 | 85 ± 1 | 8.2 ± 0.2 | 11.2 ± 0.2 | 52.6 ± 3.3 | -10.0 ± 1.9 | 4.50 ± 0.11 | 3.49 ± 0.23 | 12.66 ± 5.00 | 10.77 ± 5.06 | 1.15 ± 0.06 | 0.89 ± 0.61 | 31.64 ± 0.04 | 1.4 ± 4.6 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 84.4 ± 0.1 | 86.8 ± 0.0 | 142.1 ± 0.4 | 11.5 ± 1.0 | 5.21 ± 0.00 | 4.37 ± 0.05 | 1.55 ± 0.23 | 1.66 ± 0.23 | 1.02 ± 0.00 | 0.29 ± 0.04 | 0.14 ± 0.03 | 0.8 ± 2.5 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 52.3 ± 0.3 | 54.6 ± 0.2 | 109.1 ± 0.3 | 24.0 ± 2.0 | 5.21 ± 0.02 | 4.23 ± 0.19 | 1.72 ± 0.99 | 1.65 ± 0.96 | 0.87 ± 0.02 | 0.50 ± 0.09 | 16.66 ± 0.01 | 2.2 ± 0.3 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 33.6 ± 0.1 | 100 ± 0 | 19.7 ± 0.7 | 22.1 ± 0.1 | 68.4 ± 0.5 | 14.2 ± 7.3 | 5.19 ± 0.01 | 4.06 ± 0.00 | 1.45 ± 0.05 | 0.86 ± 0.11 | 0.97 ± 0.01 | 0.85 ± 0.75 | 31.65 ± 0.04 | 1.4 ± 1.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 72% | 83% | 100% | 101% | 101% | 99% |
| tripod_r20_mu080_s20 | 65% | 75% | 100% | 69% | 97% | 99% |
| tripod_r35_mu080_s20 | 100% | 82% | 114% | 320% | 104% | 106% |
| ripple_flat_mu080_s20 | 64% | 76% | 98% | 88% | 100% | 99% |
| ripple_r20_mu080_s20 | 69% | 97% | 100% | 72% | 75% | 99% |
| ripple_r35_mu080_s20 | 71% | 73% | 100% | 64% | 84% | 99% |
| wave_flat_mu080_s20 | 63% | 100% | 100% | 96% | 100% | 100% |
| wave_r20_mu080_s20 | 80% | 83% | 100% | 70% | 100% | 100% |
| wave_r35_mu080_s20 | 70% | 91% | 100% | 76% | 83% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 49% | 69% | 0.0% | 0.1% |
| tripod_r20_mu080_s20 | 25% | 49% | 74% | 0.0% | 0.4% |
| tripod_r35_mu080_s20 | 98% | 80% | 100% | 3.5% | 12.6% |
| ripple_flat_mu080_s20 | 30% | 86% | 78% | 1.1% | 0.1% |
| ripple_r20_mu080_s20 | 28% | 41% | 60% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 36% | 40% | 42% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 34% | 87% | 83% | 0.9% | 0.2% |
| wave_r20_mu080_s20 | 23% | 54% | 66% | 0.0% | 0.0% |
| wave_r35_mu080_s20 | 34% | 42% | 50% | 0.0% | 0.0% |
