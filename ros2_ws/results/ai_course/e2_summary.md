# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-18 21:07:04; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 8 | 5/5 (100%) | 0 | 48.5 ± 4.5 | 646 ± 60 | -74.7 ± 66.1 | -1.9 ± 0.8 | 69.3 ± 1.7 | -129.1 ± 25.6 | 3.37 ± 0.02 | 2.97 ± 0.04 | 7.04 ± 0.69 | 6.44 ± 0.67 | 2.13 ± 0.29 | 2.43 ± 0.69 | 12.51 ± 0.39 | -208.6 ± 130.1 |
| e00_course_A_rule | 8 | 0/5 (0%) | 0 | 29.0 ± 0.9 | 387 ± 12 | -86.6 ± 39.9 | -3.8 ± 0.5 | 60.8 ± 3.9 | -178.8 ± 61.5 | 3.49 ± 0.05 | 2.88 ± 0.04 | 7.11 ± 0.26 | 6.81 ± 0.27 | 3.42 ± 0.29 | 1.14 ± 0.07 | 2.50 ± 0.43 | -8.2 ± 147.7 |
| e00_course_A_fixed_tripod | 100 | 0/5 (0%) | 0 | 38.3 ± 1.0 | 38 ± 1 | -97.2 ± 8.4 | -3.8 ± 0.4 | 65.3 ± 0.6 | -165.6 ± 29.1 | 3.38 ± 0.02 | 2.86 ± 0.01 | 9.80 ± 0.55 | 9.40 ± 0.57 | 4.53 ± 0.11 | 1.77 ± 0.04 | 2.54 ± 0.05 | -30.3 ± 516.9 |
| e00_course_A_fixed_ripple | 58 | 5/5 (100%) | 0 | 43.4 ± 5.6 | 75 ± 10 | -35.1 ± 34.8 | -6.4 ± 1.0 | 54.0 ± 1.5 | -187.0 ± 56.5 | 3.44 ± 0.03 | 2.84 ± 0.02 | 7.45 ± 1.44 | 7.42 ± 1.34 | 2.03 ± 0.38 | 2.42 ± 0.65 | 11.35 ± 0.47 | -99.9 ± 372.0 |
| e00_course_A_fixed_wave | 25 | 0/5 (0%) | 0 | 8.0 ± 0.9 | 32 ± 4 | 88.3 ± 47.5 | 112.2 ± 0.2 | 155.0 ± 1.9 | -167.7 ± 94.9 | 5.37 ± 0.02 | 4.14 ± 0.06 | 6.98 ± 0.79 | 6.74 ± 0.79 | 5.98 ± 1.03 | 0.37 ± 0.08 | 0.94 ± 0.10 | -9.4 ± 3.9 |
| e01_course_B_ai | 8 | 5/5 (100%) | 0 | 64.2 ± 7.7 | 855 ± 103 | -112.1 ± 26.0 | -3.3 ± 1.1 | 79.8 ± 4.6 | -182.1 ± 52.5 | 3.41 ± 0.03 | 3.00 ± 0.03 | 4.27 ± 0.40 | 3.88 ± 0.44 | 1.91 ± 0.22 | 1.11 ± 0.03 | 7.92 ± 0.26 | -31.8 ± 54.5 |
| e01_course_B_rule | 8 | 3/5 (60%) | 1 (pitch) | 36.6 ± 7.5 | 488 ± 100 | -110.9 ± 54.2 | -2.4 ± 0.7 | 76.6 ± 4.4 | -248.2 ± 50.6 | 3.72 ± 0.06 | 3.08 ± 0.04 | 6.50 ± 1.18 | 6.08 ± 1.18 | 3.40 ± 0.70 | 1.24 ± 0.13 | 9.47 ± 0.59 | 143.1 ± 541.0 |
| e01_course_B_fixed_tripod | 100 | 2/5 (40%) | 0 | 44.7 ± 10.9 | 45 ± 11 | -104.7 ± 17.6 | -2.5 ± 0.7 | 69.2 ± 2.8 | -231.8 ± 65.5 | 3.41 ± 0.04 | 2.87 ± 0.05 | 7.75 ± 2.28 | 7.18 ± 2.15 | 3.37 ± 1.01 | 1.27 ± 0.07 | 8.21 ± 0.23 | -21.2 ± 129.5 |
| e01_course_B_fixed_ripple | 58 | 5/5 (100%) | 0 | 43.5 ± 0.9 | 75 ± 1 | -103.1 ± 0.7 | -6.6 ± 0.5 | 63.5 ± 3.6 | -187.1 ± 43.0 | 3.52 ± 0.05 | 2.95 ± 0.02 | 2.97 ± 0.20 | 3.06 ± 0.20 | 1.96 ± 0.09 | 1.00 ± 0.06 | 7.68 ± 0.08 | 228.6 ± 169.1 |
| e01_course_B_fixed_wave | 25 | 0/5 (0%) | 0 | 11.8 ± 0.5 | 47 ± 2 | 14.7 ± 0.1 | 16.6 ± 0.2 | 65.2 ± 2.3 | -73.5 ± 0.1 | 4.10 ± 0.03 | 3.53 ± 0.02 | 2.82 ± 0.53 | 2.70 ± 0.54 | 2.77 ± 0.13 | 0.95 ± 0.12 | 16.00 ± 0.03 | 4.2 ± 2.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 77% | 100% | 100% | 103% | 286% | 105% |
| e00_course_A_rule | 100% | 134% | 110% | 105% | 105% | 104% |
| e00_course_A_fixed_tripod | 100% | 103% | 100% | 138% | 105% | 104% |
| e00_course_A_fixed_ripple | 97% | 100% | 100% | 103% | 105% | 104% |
| e00_course_A_fixed_wave | 100% | 47% | 100% | 102% | 103% | 102% |
| e01_course_B_ai | 100% | 105% | 100% | 103% | 105% | 105% |
| e01_course_B_rule | 100% | 289% | 177% | 105% | 237% | 105% |
| e01_course_B_fixed_tripod | 100% | 162% | 110% | 104% | 105% | 105% |
| e01_course_B_fixed_ripple | 100% | 150% | 108% | 104% | 105% | 104% |
| e01_course_B_fixed_wave | 54% | 38% | 61% | 101% | 102% | 101% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_ai | 43% | 96% | 94% | 4.5% | 4.6% |
| e00_course_A_rule | 40% | 100% | 100% | 11.5% | 7.3% |
| e00_course_A_fixed_tripod | 46% | 100% | 100% | 8.7% | 12.6% |
| e00_course_A_fixed_ripple | 31% | 100% | 94% | 7.0% | 5.1% |
| e00_course_A_fixed_wave | 86% | 97% | 99% | 4.7% | 7.3% |
| e01_course_B_ai | 46% | 97% | 87% | 4.5% | 2.5% |
| e01_course_B_rule | 45% | 100% | 94% | 7.1% | 3.5% |
| e01_course_B_fixed_tripod | 45% | 100% | 90% | 7.1% | 2.7% |
| e01_course_B_fixed_ripple | 38% | 100% | 88% | 9.0% | 2.1% |
| e01_course_B_fixed_wave | 25% | 99% | 90% | 6.2% | 0.6% |
