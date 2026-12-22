# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 14:49:13; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 127 | 0/1 (0%) | 0 | 47.9 ± 0.0 | 38 ± 0 | -88.3 ± 0.0 | -7.0 ± 0.0 | 98.8 ± 0.0 | -145.1 ± 0.0 | 3.62 ± 0.00 | 3.00 ± 0.00 | 16.41 ± 0.00 | 15.47 ± 0.00 | 5.10 ± 0.00 | 2.68 ± 0.00 | 13.48 ± 0.00 | 132.3 ± 0.0 |
| e01_course_B_fixed_ripple | 68 | 1/1 (100%) | 0 | 63.0 ± 0.0 | 93 ± 0 | -82.0 ± 0.0 | -5.1 ± 0.0 | 78.9 ± 0.0 | -242.0 ± 0.0 | 3.65 ± 0.00 | 3.11 ± 0.00 | 3.13 ± 0.00 | 3.37 ± 0.00 | 1.31 ± 0.00 | 0.92 ± 0.00 | 8.34 ± 0.00 | -29.8 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 86% | 150% | 100% | 103% | 182% | 105% |
| e01_course_B_fixed_ripple | 57% | 90% | 100% | 102% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_fixed_tripod | 71% | 101% | 99% | 8.8% | 8.6% |
| e01_course_B_fixed_ripple | 40% | 100% | 87% | 9.0% | 1.7% |
