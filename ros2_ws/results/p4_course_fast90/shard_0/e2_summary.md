# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 14:59:41; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 8 | 2/5 (40%) | 2 (roll) | 38.0 ± 14.0 | 507 ± 186 | -108.9 ± 40.8 | -6.1 ± 2.6 | 70.8 ± 7.5 | -196.4 ± 44.4 | 3.64 ± 0.10 | 3.12 ± 0.06 | 22.17 ± 5.04 | 21.64 ± 5.01 | 4.05 ± 1.58 | 3.49 ± 3.35 | 10.96 ± 4.77 | -557.7 ± 288.6 |
| e00_course_A_fixed_ripple | 68 | 5/5 (100%) | 0 | 62.9 ± 1.4 | 93 ± 2 | -34.3 ± 13.5 | -2.4 ± 0.9 | 59.1 ± 0.8 | -148.7 ± 56.6 | 3.51 ± 0.02 | 2.99 ± 0.01 | 7.24 ± 0.37 | 7.68 ± 0.48 | 1.38 ± 0.06 | 1.69 ± 0.19 | 13.54 ± 0.12 | 36.9 ± 48.4 |
| e01_course_B_rule | 8 | 5/5 (100%) | 0 | 56.5 ± 4.1 | 753 ± 55 | -123.1 ± 39.4 | -3.3 ± 1.5 | 85.4 ± 3.7 | -197.3 ± 52.7 | 3.77 ± 0.08 | 3.24 ± 0.07 | 8.85 ± 1.22 | 8.53 ± 1.22 | 2.24 ± 0.34 | 1.03 ± 0.06 | 9.44 ± 0.21 | 193.7 ± 229.6 |
| e01_course_B_fixed_wave | 27 | 4/4 (100%) | 0 | 25.1 ± 0.3 | 92 ± 1 | -76.9 ± 14.4 | -0.3 ± 1.5 | 88.3 ± 2.1 | -205.4 ± 63.2 | 4.12 ± 0.03 | 3.42 ± 0.01 | 1.91 ± 0.32 | 1.88 ± 0.28 | 1.50 ± 0.06 | 0.73 ± 0.12 | 8.45 ± 0.06 | 135.6 ± 50.9 |
| e02_course_C_fixed_tripod | 127 | 5/5 (100%) | 0 | 112.1 ± 7.1 | 88 ± 6 | -23.9 ± 32.6 | -0.6 ± 0.5 | 105.6 ± 3.3 | -155.6 ± 65.3 | 3.95 ± 0.05 | 2.99 ± 0.06 | 8.70 ± 1.13 | 9.02 ± 0.84 | 1.56 ± 0.17 | 1.34 ± 0.07 | 9.41 ± 0.31 | 230.7 ± 251.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 103% | 143% | 154% | 105% | 165% | 105% |
| e00_course_A_fixed_ripple | 59% | 94% | 100% | 102% | 105% | 102% |
| e01_course_B_rule | 100% | 145% | 115% | 104% | 261% | 106% |
| e01_course_B_fixed_wave | 100% | 98% | 100% | 103% | 105% | 103% |
| e02_course_C_fixed_tripod | 100% | 100% | 100% | 128% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_ai | 64% | 100% | 100% | 10.7% | 9.5% |
| e00_course_A_fixed_ripple | 37% | 100% | 80% | 6.9% | 1.9% |
| e01_course_B_rule | 53% | 100% | 99% | 8.7% | 6.1% |
| e01_course_B_fixed_wave | 32% | 100% | 88% | 9.7% | 2.0% |
| e02_course_C_fixed_tripod | 56% | 99% | 93% | 5.8% | 4.0% |
