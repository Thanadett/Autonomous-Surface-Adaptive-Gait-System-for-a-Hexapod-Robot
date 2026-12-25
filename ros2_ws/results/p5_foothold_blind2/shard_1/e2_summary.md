# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 12:42:33; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 104 | 6/6 (100%) | 0 | 105.3 ± 0.3 | 101 ± 0 | 41.8 ± 0.3 | 45.3 ± 0.5 | 87.5 ± 0.7 | -241.2 ± 74.5 | 3.44 ± 0.02 | 3.01 ± 0.04 | 4.00 ± 0.41 | 1.75 ± 0.23 | 0.96 ± 0.00 | 0.53 ± 0.26 | 19.16 ± 0.01 | 2.2 ± 3.8 |
| tripod_obst40_s35 | 104 | 0/6 (0%) | 0 | 27.5 ± 8.8 | 26 ± 8 | -127.5 ± 109.0 | 0.2 ± 2.5 | 92.7 ± 4.8 | -287.1 ± 40.6 | 3.76 ± 0.10 | 3.08 ± 0.10 | 21.99 ± 5.92 | 20.95 ± 5.67 | 9.88 ± 3.30 | 2.44 ± 0.40 | 3.27 ± 0.65 | 9.7 ± 123.3 |
| ripple_r20_s35 | 56 | 6/6 (100%) | 0 | 58.2 ± 0.1 | 105 ± 0 | 68.9 ± 0.3 | 72.3 ± 0.3 | 110.3 ± 0.6 | -264.2 ± 29.1 | 4.28 ± 0.00 | 3.45 ± 0.03 | 1.53 ± 0.14 | 2.31 ± 0.31 | 0.95 ± 0.01 | 0.43 ± 0.29 | 19.16 ± 0.00 | -0.5 ± 0.4 |
| ripple_obst40_s35 | 56 | 0/6 (0%) | 0 | 12.8 ± 0.4 | 23 ± 1 | -134.7 ± 48.5 | -17.8 ± 0.7 | 13.8 ± 1.4 | -290.0 ± 7.1 | 2.91 ± 0.08 | 2.42 ± 0.05 | 7.53 ± 0.81 | 8.11 ± 0.74 | 9.96 ± 0.43 | 1.98 ± 0.01 | 5.97 ± 0.16 | -7.2 ± 8.8 |
| wave_r20_s35 | 22 | 6/6 (100%) | 0 | 23.3 ± 0.0 | 104 ± 0 | 83.9 ± 0.4 | 86.5 ± 0.1 | 134.9 ± 0.3 | -280.0 ± 24.3 | 5.15 ± 0.00 | 3.95 ± 0.03 | 0.65 ± 0.06 | 0.73 ± 0.08 | 0.96 ± 0.01 | 0.72 ± 0.43 | 19.16 ± 0.00 | 5.0 ± 1.8 |
| wave_obst40_s35 | 22 | 0/6 (0%) | 0 | 6.6 ± 0.9 | 30 ± 4 | -121.1 ± 104.4 | -11.5 ± 7.8 | 21.3 ± 4.5 | -285.6 ± 15.3 | 3.19 ± 0.06 | 2.68 ± 0.05 | 5.36 ± 1.21 | 5.58 ± 1.04 | 10.31 ± 1.48 | 1.59 ± 0.08 | 7.08 ± 0.71 | 8.8 ± 19.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 53% | 100% | 100% | 54% | 100% | 99% |
| tripod_obst40_s35 | 108% | 246% | 166% | 105% | 803% | 104% |
| ripple_r20_s35 | 58% | 100% | 100% | 56% | 100% | 100% |
| ripple_obst40_s35 | 87% | 154% | 112% | 104% | 353% | 104% |
| wave_r20_s35 | 47% | 100% | 100% | 68% | 100% | 100% |
| wave_obst40_s35 | 119% | 120% | 100% | 105% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 22% | 69% | 75% | 0.2% | 0.2% |
| tripod_obst40_s35 | 99% | 100% | 100% | 9.9% | 12.8% |
| ripple_r20_s35 | 23% | 84% | 78% | 0.0% | 0.0% |
| ripple_obst40_s35 | 47% | 100% | 92% | 17.0% | 2.6% |
| wave_r20_s35 | 25% | 86% | 78% | 0.4% | 0.0% |
| wave_obst40_s35 | 45% | 100% | 89% | 17.9% | 2.9% |
