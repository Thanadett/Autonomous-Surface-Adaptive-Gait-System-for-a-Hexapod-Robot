# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:21:27; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 127 | 2/5 (40%) | 3 (roll) | 90.9 ± 6.7 | 71 ± 5 | -117.8 ± 46.1 | -6.7 ± 4.6 | 84.3 ± 3.7 | -238.2 ± 74.3 | 3.45 ± 0.06 | 3.02 ± 0.03 | 9.85 ± 1.05 | 8.82 ± 1.06 | 2.02 ± 0.20 | 2.08 ± 0.63 | 5.83 ± 0.07 | 485.9 ± 591.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 128% | 148% | 113% | 105% | 233% | 105% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 62% | 100% | 98% | 7.1% | 6.0% |
