# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 19:42:05; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 132.7 ± 0.1 | 94 ± 0 | 72.9 ± 0.4 | 76.6 ± 1.3 | 111.3 ± 8.8 | 69.2 ± 0.7 | 3.56 ± 0.23 | 3.27 ± 0.28 | 7.93 ± 7.11 | 6.96 ± 7.29 | 1.04 ± 0.02 | 0.08 ± 0.05 | 0.19 ± 0.10 | 0.4 ± 0.7 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 130.3 ± 0.1 | 92 ± 0 | 49.1 ± 0.7 | 51.9 ± 0.5 | 91.1 ± 1.4 | 47.8 ± 0.3 | 3.43 ± 0.05 | 3.19 ± 0.07 | 4.62 ± 0.17 | 1.45 ± 0.30 | 0.94 ± 0.00 | 0.45 ± 0.12 | 16.66 ± 0.03 | 0.2 ± 2.2 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 119.3 ± 0.6 | 85 ± 0 | 18.1 ± 0.7 | 20.6 ± 0.4 | 55.0 ± 0.7 | 16.9 ± 0.4 | 3.39 ± 0.03 | 3.19 ± 0.06 | 9.27 ± 0.10 | 5.95 ± 0.58 | 0.91 ± 0.02 | 0.57 ± 0.30 | 31.64 ± 0.03 | 3.1 ± 2.0 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.2 ± 0.1 | 104 ± 0 | 99.4 ± 0.1 | 102.7 ± 0.3 | 117.7 ± 0.1 | -7.6 ± 2.2 | 4.10 ± 0.01 | 2.90 ± 0.09 | 1.99 ± 0.33 | 3.28 ± 0.33 | 0.91 ± 0.00 | 0.17 ± 0.06 | 0.15 ± 0.07 | 1.7 ± 0.6 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 81.3 ± 0.0 | 103 ± 0 | 52.0 ± 34.1 | 74.5 ± 0.2 | 108.4 ± 1.2 | 1.6 ± 0.3 | 4.15 ± 0.03 | 3.19 ± 0.02 | 3.82 ± 1.12 | 5.39 ± 1.07 | 0.70 ± 0.00 | 0.21 ± 0.05 | 16.67 ± 0.02 | 2.3 ± 0.7 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 76.9 ± 0.1 | 98 ± 0 | 37.6 ± 0.3 | 40.4 ± 0.3 | 77.4 ± 0.7 | 19.6 ± 1.3 | 4.12 ± 0.00 | 3.16 ± 0.07 | 3.97 ± 0.34 | 3.18 ± 0.43 | 0.89 ± 0.01 | 0.94 ± 0.50 | 31.67 ± 0.02 | 2.5 ± 1.1 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.3 ± 0.0 | 105 ± 0 | 81.2 ± 60.7 | 118.4 ± 0.1 | 139.8 ± 0.2 | 3.4 ± 0.0 | 5.03 ± 0.00 | 3.60 ± 0.03 | 1.95 ± 0.02 | 2.92 ± 0.02 | 1.15 ± 0.01 | 0.11 ± 0.02 | 0.09 ± 0.02 | 1.2 ± 1.1 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 86.4 ± 0.3 | 89.2 ± 0.2 | 133.8 ± 0.3 | -4.5 ± 3.6 | 5.06 ± 0.01 | 3.13 ± 0.03 | 2.57 ± 0.33 | 4.41 ± 0.26 | 0.82 ± 0.01 | 0.77 ± 0.28 | 16.73 ± 0.02 | 2.5 ± 0.4 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 33.6 ± 0.1 | 100 ± 0 | 50.7 ± 0.6 | 53.2 ± 0.3 | 98.7 ± 0.2 | 16.8 ± 1.0 | 5.05 ± 0.01 | 3.09 ± 0.04 | 2.83 ± 0.53 | 3.15 ± 0.53 | 0.97 ± 0.00 | 1.08 ± 0.84 | 31.69 ± 0.04 | 0.9 ± 2.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 49% | 46% | 70% | 74% | 100% | 99% |
| tripod_r20_mu080_s20 | 47% | 48% | 68% | 69% | 101% | 99% |
| tripod_r35_mu080_s20 | 47% | 48% | 69% | 94% | 100% | 99% |
| ripple_flat_mu080_s20 | 47% | 47% | 69% | 66% | 100% | 99% |
| ripple_r20_mu080_s20 | 49% | 58% | 76% | 100% | 100% | 99% |
| ripple_r35_mu080_s20 | 47% | 50% | 72% | 100% | 100% | 99% |
| wave_flat_mu080_s20 | 49% | 48% | 69% | 50% | 100% | 100% |
| wave_r20_mu080_s20 | 45% | 56% | 76% | 100% | 100% | 93% |
| wave_r35_mu080_s20 | 46% | 51% | 71% | 100% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 72% | 63% | 0.2% | 0.1% |
| tripod_r20_mu080_s20 | 24% | 70% | 76% | 0.4% | 0.3% |
| tripod_r35_mu080_s20 | 33% | 74% | 63% | 0.1% | 0.2% |
| ripple_flat_mu080_s20 | 40% | 59% | 74% | 1.1% | 0.1% |
| ripple_r20_mu080_s20 | 22% | 56% | 65% | 0.1% | 0.0% |
| ripple_r35_mu080_s20 | 33% | 51% | 53% | 0.0% | 0.0% |
| wave_flat_mu080_s20 | 24% | 100% | 100% | 11.6% | 9.3% |
| wave_r20_mu080_s20 | 22% | 81% | 75% | 0.0% | 0.0% |
| wave_r35_mu080_s20 | 33% | 51% | 47% | 0.1% | 0.0% |
