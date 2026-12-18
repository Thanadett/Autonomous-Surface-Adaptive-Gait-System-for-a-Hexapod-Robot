# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-18 21:03:07; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 8 | 1/1 (100%) | 0 | 47.2 ± 0.0 | 630 ± 0 | -165.0 ± 0.0 | -2.2 ± 0.0 | 69.1 ± 0.0 | -165.0 ± 0.0 | 3.36 ± 0.00 | 2.94 ± 0.00 | 6.44 ± 0.00 | 5.94 ± 0.00 | 2.25 ± 0.00 | 2.73 ± 0.00 | 11.54 ± 0.00 | -317.4 ± 0.0 |
| e00_course_A_fixed_tripod | 100 | 0/1 (0%) | 0 | 35.1 ± 0.0 | 35 ± 0 | -84.8 ± 0.0 | -3.8 ± 0.0 | 70.8 ± 0.0 | -174.9 ± 0.0 | 3.42 ± 0.00 | 2.86 ± 0.00 | 9.71 ± 0.00 | 9.32 ± 0.00 | 5.15 ± 0.00 | 1.84 ± 0.00 | 2.80 ± 0.00 | -445.5 ± 0.0 |
| e00_course_A_fixed_ripple | 58 | 1/1 (100%) | 0 | 48.5 ± 0.0 | 84 ± 0 | -17.7 ± 0.0 | -5.9 ± 0.0 | 52.2 ± 0.0 | -120.9 ± 0.0 | 3.46 ± 0.00 | 2.91 ± 0.00 | 6.65 ± 0.00 | 6.68 ± 0.00 | 1.68 ± 0.00 | 2.23 ± 0.00 | 11.45 ± 0.00 | 242.4 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_ai | 80% | 100% | 100% | 104% | 105% | 104% |
| e00_course_A_fixed_tripod | 100% | 107% | 100% | 151% | 106% | 104% |
| e00_course_A_fixed_ripple | 100% | 77% | 100% | 102% | 105% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_ai | 43% | 98% | 98% | 5.2% | 5.1% |
| e00_course_A_fixed_tripod | 46% | 100% | 101% | 8.7% | 13.7% |
| e00_course_A_fixed_ripple | 32% | 100% | 91% | 6.8% | 3.9% |
