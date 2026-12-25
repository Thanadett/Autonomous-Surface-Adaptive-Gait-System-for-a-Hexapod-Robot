# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 15:00:15; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 127 | 0/5 (0%) | 1 (roll) | 48.4 ± 6.8 | 38 ± 5 | -64.5 ± 24.9 | -4.7 ± 2.1 | 74.6 ± 6.4 | -215.2 ± 66.2 | 3.45 ± 0.06 | 2.96 ± 0.04 | 14.45 ± 0.92 | 13.49 ± 0.95 | 4.44 ± 0.62 | 3.78 ± 2.65 | 8.45 ± 3.00 | -162.7 ± 599.6 |
| e01_course_B_ai | 8 | 3/5 (60%) | 1 (roll) | 39.4 ± 4.1 | 525 ± 55 | -132.0 ± 58.5 | -7.0 ± 5.1 | 72.7 ± 9.3 | -275.7 ± 36.1 | 3.67 ± 0.14 | 3.05 ± 0.10 | 10.67 ± 1.85 | 10.42 ± 1.69 | 3.33 ± 0.72 | 3.29 ± 4.74 | 8.79 ± 0.86 | 108.4 ± 599.9 |
| e01_course_B_fixed_ripple | 68 | 5/5 (100%) | 0 | 63.1 ± 0.9 | 93 ± 1 | -87.4 ± 19.5 | -5.5 ± 0.4 | 76.4 ± 1.6 | -232.0 ± 73.6 | 3.62 ± 0.01 | 3.10 ± 0.01 | 3.01 ± 0.25 | 3.28 ± 0.24 | 1.27 ± 0.03 | 0.93 ± 0.04 | 8.38 ± 0.05 | 10.9 ± 50.5 |
| e02_course_C_rule | 8 | 5/5 (100%) | 0 | 58.5 ± 7.1 | 781 ± 94 | -98.7 ± 26.2 | -3.0 ± 1.8 | 97.1 ± 8.0 | -232.0 ± 69.7 | 4.20 ± 0.10 | 3.25 ± 0.08 | 10.77 ± 1.00 | 10.87 ± 0.89 | 2.07 ± 0.52 | 1.38 ± 0.20 | 10.54 ± 0.73 | 162.5 ± 301.7 |
| e02_course_C_fixed_wave | 27 | 5/5 (100%) | 0 | 25.8 ± 0.4 | 94 ± 2 | -20.8 ± 0.6 | -0.2 ± 1.2 | 98.3 ± 3.8 | -174.5 ± 84.2 | 4.32 ± 0.06 | 3.30 ± 0.03 | 2.72 ± 0.18 | 2.88 ± 0.18 | 1.66 ± 0.05 | 0.92 ± 0.02 | 9.85 ± 0.10 | 56.4 ± 58.4 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 100% | 176% | 127% | 132% | 292% | 105% |
| e01_course_B_ai | 100% | 201% | 171% | 105% | 140% | 194% |
| e01_course_B_fixed_ripple | 90% | 94% | 100% | 102% | 105% | 104% |
| e02_course_C_rule | 100% | 111% | 114% | 128% | 392% | 106% |
| e02_course_C_fixed_wave | 74% | 100% | 100% | 101% | 105% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 60% | 100% | 100% | 7.2% | 10.4% |
| e01_course_B_ai | 67% | 100% | 93% | 15.3% | 4.4% |
| e01_course_B_fixed_ripple | 38% | 100% | 85% | 9.1% | 1.2% |
| e02_course_C_rule | 53% | 100% | 96% | 7.5% | 5.2% |
| e02_course_C_fixed_wave | 39% | 100% | 86% | 8.6% | 1.8% |
