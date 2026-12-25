# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 14:59:58; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_rule | 8 | 0/5 (0%) | 0 | 22.6 ± 6.7 | 302 ± 90 | -130.7 ± 116.5 | -6.9 ± 3.2 | 55.9 ± 9.4 | -263.6 ± 26.0 | 3.47 ± 0.10 | 2.95 ± 0.08 | 14.66 ± 2.46 | 14.23 ± 2.36 | 5.39 ± 2.16 | 2.88 ± 2.00 | 7.63 ± 2.54 | -209.8 ± 559.7 |
| e00_course_A_fixed_wave | 27 | 0/5 (0%) | 0 | 17.4 ± 0.4 | 64 ± 1 | -34.5 ± 31.7 | -2.1 ± 0.4 | 71.6 ± 4.1 | -202.7 ± 54.9 | 3.79 ± 0.02 | 3.03 ± 0.02 | 5.41 ± 0.33 | 5.17 ± 0.33 | 3.53 ± 0.16 | 1.27 ± 0.04 | 4.19 ± 0.60 | -96.3 ± 162.6 |
| e01_course_B_fixed_tripod | 127 | 5/5 (100%) | 0 | 113.2 ± 5.6 | 89 ± 4 | -83.3 ± 1.9 | -3.7 ± 1.1 | 85.9 ± 3.3 | -163.2 ± 47.5 | 3.36 ± 0.07 | 2.99 ± 0.03 | 6.36 ± 1.46 | 5.37 ± 1.59 | 1.40 ± 0.13 | 0.96 ± 0.04 | 7.69 ± 0.20 | -52.3 ± 502.0 |
| e02_course_C_ai | 8 | 5/5 (100%) | 0 | 45.8 ± 12.0 | 610 ± 160 | -113.2 ± 22.0 | -0.7 ± 2.4 | 98.7 ± 6.9 | -210.0 ± 57.0 | 4.28 ± 0.15 | 3.30 ± 0.15 | 16.36 ± 1.43 | 16.32 ± 1.49 | 3.60 ± 0.93 | 1.56 ± 0.19 | 8.80 ± 0.57 | 141.3 ± 739.6 |
| e02_course_C_fixed_ripple | 68 | 4/4 (100%) | 0 | 65.1 ± 0.8 | 96 ± 1 | -19.7 ± 2.0 | -4.3 ± 0.7 | 84.7 ± 0.4 | -113.9 ± 4.6 | 4.04 ± 0.02 | 2.98 ± 0.01 | 6.18 ± 0.33 | 7.34 ± 0.38 | 1.35 ± 0.01 | 1.40 ± 0.04 | 9.90 ± 0.08 | 72.0 ± 94.1 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_rule | 100% | 313% | 242% | 104% | 262% | 145% |
| e00_course_A_fixed_wave | 100% | 100% | 100% | 145% | 247% | 106% |
| e01_course_B_fixed_tripod | 100% | 109% | 100% | 102% | 203% | 105% |
| e02_course_C_ai | 101% | 121% | 123% | 105% | 209% | 105% |
| e02_course_C_fixed_ripple | 55% | 100% | 100% | 102% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_rule | 44% | 100% | 100% | 10.7% | 10.1% |
| e00_course_A_fixed_wave | 36% | 100% | 98% | 13.6% | 5.5% |
| e01_course_B_fixed_tripod | 50% | 96% | 88% | 4.6% | 3.2% |
| e02_course_C_ai | 84% | 100% | 100% | 13.7% | 7.7% |
| e02_course_C_fixed_ripple | 39% | 100% | 82% | 8.3% | 0.9% |
