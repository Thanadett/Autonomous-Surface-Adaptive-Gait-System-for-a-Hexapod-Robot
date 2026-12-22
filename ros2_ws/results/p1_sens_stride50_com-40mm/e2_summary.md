# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 21:09:22; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 103 | 3/3 (100%) | 0 | 102.6 ± 0.2 | 99 ± 0 | 53.7 ± 0.4 | 55.6 ± 0.2 | 89.2 ± 1.4 | -150.1 ± 175.5 | 3.60 ± 0.05 | 3.05 ± 0.05 | 2.44 ± 0.35 | 1.93 ± 0.40 | 0.99 ± 0.01 | 0.06 ± 0.01 | 0.21 ± 0.03 | -0.1 ± 0.7 |
| tripod_r20_mu080_s20 | 103 | 3/3 (100%) | 0 | 99.5 ± 0.2 | 96 ± 0 | 23.9 ± 0.5 | 26.3 ± 0.1 | 56.1 ± 1.0 | -231.7 ± 68.8 | 3.53 ± 0.03 | 3.02 ± 0.08 | 2.62 ± 0.28 | 1.28 ± 0.29 | 0.93 ± 0.00 | 0.69 ± 0.18 | 16.27 ± 0.04 | 2.4 ± 8.3 |
| tripod_r35_mu080_s20 | 103 | 0/3 (0%) | 3 (pitch, roll) | -287.9 ± 53.0 | -279 ± 51 | -38.9 ± 4.9 | -30.1 ± 3.6 | 37.2 ± 8.6 | -211.1 ± 31.8 | 4.37 ± 0.21 | 1.82 ± 0.32 | 40.03 ± 3.78 | 40.30 ± 4.22 | 0.59 ± 0.21 | 7.74 ± 2.34 | 44.68 ± 2.84 | -27.1 ± 38.8 |
| ripple_flat_mu080_s20 | 56 | 3/3 (100%) | 0 | 59.3 ± 0.1 | 105 ± 0 | 69.0 ± 0.1 | 70.7 ± 0.2 | 109.1 ± 0.4 | -234.2 ± 9.0 | 4.38 ± 0.01 | 3.32 ± 0.02 | 1.22 ± 0.15 | 1.68 ± 0.22 | 1.04 ± 0.00 | 0.13 ± 0.02 | 0.16 ± 0.07 | 0.4 ± 1.2 |
| ripple_r20_mu080_s20 | 56 | 3/3 (100%) | 0 | 59.1 ± 0.1 | 105 ± 0 | 38.5 ± 0.4 | 40.2 ± 0.2 | 80.2 ± 0.8 | -300.3 ± 13.7 | 4.37 ± 0.01 | 3.17 ± 0.10 | 1.08 ± 0.22 | 1.41 ± 0.33 | 0.90 ± 0.01 | 0.15 ± 0.09 | 16.22 ± 0.01 | 0.5 ± 0.7 |
| ripple_r35_mu080_s20 | 56 | 3/3 (100%) | 0 | 38.6 ± 1.5 | 68 ± 3 | 7.9 ± 0.6 | 9.6 ± 0.1 | 44.7 ± 0.5 | -264.1 ± 33.2 | 4.41 ± 0.02 | 3.08 ± 0.03 | 6.18 ± 0.30 | 5.27 ± 0.20 | 1.40 ± 0.05 | 0.81 ± 0.57 | 31.24 ± 0.03 | 5.6 ± 2.9 |
| wave_flat_mu080_s20 | 24 | 3/3 (100%) | 0 | 25.7 ± 0.0 | 105 ± 0 | 76.5 ± 0.1 | 78.1 ± 0.2 | 137.2 ± 0.9 | -267.7 ± 33.2 | 5.30 ± 0.02 | 3.91 ± 0.08 | 0.52 ± 0.06 | 0.62 ± 0.08 | 0.92 ± 0.01 | 0.17 ± 0.02 | 0.13 ± 0.03 | 1.9 ± 0.6 |
| wave_r20_mu080_s20 | 24 | 3/3 (100%) | 0 | 25.6 ± 0.0 | 105 ± 0 | 45.7 ± 0.5 | 47.0 ± 0.1 | 104.6 ± 0.8 | -163.3 ± 169.5 | 5.27 ± 0.02 | 3.79 ± 0.01 | 0.60 ± 0.11 | 0.75 ± 0.17 | 0.83 ± 0.01 | 0.35 ± 0.33 | 16.26 ± 0.06 | 0.4 ± 1.3 |
| wave_r35_mu080_s20 | 24 | 3/3 (100%) | 0 | 24.5 ± 0.3 | 100 ± 1 | 13.9 ± 0.6 | 15.4 ± 0.5 | 63.8 ± 0.8 | -192.1 ± 177.2 | 5.27 ± 0.02 | 3.64 ± 0.06 | 0.81 ± 0.06 | 0.61 ± 0.08 | 0.95 ± 0.01 | 1.01 ± 0.70 | 31.27 ± 0.04 | 1.9 ± 2.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 78% | 87% | 96% | 101% | 100% | 99% |
| tripod_r20_mu080_s20 | 79% | 81% | 89% | 51% | 72% | 101% |
| tripod_r35_mu080_s20 | 82% | 100% | 96% | 105% | 103% | 105% |
| ripple_flat_mu080_s20 | 94% | 89% | 100% | 79% | 100% | 100% |
| ripple_r20_mu080_s20 | 77% | 100% | 100% | 100% | 79% | 100% |
| ripple_r35_mu080_s20 | 71% | 100% | 100% | 100% | 100% | 99% |
| wave_flat_mu080_s20 | 78% | 54% | 83% | 84% | 100% | 100% |
| wave_r20_mu080_s20 | 57% | 50% | 80% | 61% | 100% | 100% |
| wave_r35_mu080_s20 | 62% | 50% | 79% | 68% | 73% | 88% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 45% | 37% | 71% | 0.1% | 0.1% |
| tripod_r20_mu080_s20 | 25% | 39% | 77% | 0.0% | 0.2% |
| tripod_r35_mu080_s20 | 55% | 50% | 100% | 0.8% | 10.1% |
| ripple_flat_mu080_s20 | 40% | 77% | 82% | 0.2% | 0.1% |
| ripple_r20_mu080_s20 | 23% | 32% | 73% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 34% | 37% | 45% | 0.0% | 0.2% |
| wave_flat_mu080_s20 | 28% | 84% | 90% | 1.2% | 0.0% |
| wave_r20_mu080_s20 | 24% | 41% | 72% | 0.0% | 0.1% |
| wave_r35_mu080_s20 | 32% | 32% | 53% | 0.0% | 0.0% |
