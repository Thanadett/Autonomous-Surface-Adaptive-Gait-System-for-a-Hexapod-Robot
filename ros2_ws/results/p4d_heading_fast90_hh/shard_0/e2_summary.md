# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:05:50; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 127 | 5/5 (100%) | 0 | 102.9 ± 3.8 | 81 ± 3 | -43.4 ± 31.2 | -4.6 ± 0.8 | 82.6 ± 2.0 | -196.6 ± 61.4 | 3.30 ± 0.02 | 2.96 ± 0.02 | 8.52 ± 1.32 | 7.46 ± 1.30 | 1.76 ± 0.10 | 1.29 ± 0.09 | 7.85 ± 0.14 | 8.0 ± 27.0 |
| e01_course_H_fixed_ripple | 68 | 5/5 (100%) | 0 | 61.3 ± 1.8 | 91 ± 3 | -35.8 ± 20.0 | -7.1 ± 1.5 | 64.4 ± 2.9 | -220.0 ± 70.7 | 3.47 ± 0.04 | 3.00 ± 0.03 | 3.99 ± 0.24 | 4.24 ± 0.26 | 1.36 ± 0.05 | 1.13 ± 0.04 | 6.39 ± 0.08 | -70.8 ± 189.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 100% | 133% | 100% | 104% | 275% | 105% |
| e01_course_H_fixed_ripple | 100% | 122% | 100% | 102% | 157% | 105% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 53% | 100% | 98% | 6.7% | 5.3% |
| e01_course_H_fixed_ripple | 38% | 100% | 86% | 9.9% | 2.2% |
