# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 14:49:30; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_ripple | 68 | 1/1 (100%) | 0 | 64.2 ± 0.0 | 95 ± 0 | -40.6 ± 0.0 | -2.7 ± 0.0 | 58.2 ± 0.0 | -248.7 ± 0.0 | 3.51 ± 0.00 | 3.00 ± 0.00 | 7.26 ± 0.00 | 7.67 ± 0.00 | 1.35 ± 0.00 | 1.76 ± 0.00 | 13.50 ± 0.00 | 4.0 ± 0.0 |
| e02_course_C_fixed_tripod | 127 | 1/1 (100%) | 0 | 117.7 ± 0.0 | 92 ± 0 | -81.1 ± 0.0 | -1.1 ± 0.0 | 103.0 ± 0.0 | -268.8 ± 0.0 | 3.94 ± 0.00 | 2.95 ± 0.00 | 7.97 ± 0.00 | 8.61 ± 0.00 | 1.41 ± 0.00 | 1.35 ± 0.00 | 9.80 ± 0.00 | 40.8 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_A_fixed_ripple | 55% | 87% | 100% | 101% | 104% | 101% |
| e02_course_C_fixed_tripod | 59% | 114% | 100% | 101% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_A_fixed_ripple | 35% | 100% | 80% | 7.6% | 1.4% |
| e02_course_C_fixed_tripod | 54% | 99% | 87% | 5.6% | 3.2% |
