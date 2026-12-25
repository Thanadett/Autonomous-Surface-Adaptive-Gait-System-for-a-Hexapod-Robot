# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:06:10; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 68 | 5/5 (100%) | 0 | 63.1 ± 1.2 | 93 ± 2 | -22.4 ± 4.8 | -6.0 ± 1.7 | 55.1 ± 1.2 | -259.8 ± 25.0 | 3.45 ± 0.04 | 2.94 ± 0.04 | 5.23 ± 0.34 | 5.93 ± 0.32 | 1.40 ± 0.02 | 1.32 ± 0.04 | 8.25 ± 0.07 | 18.1 ± 12.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 100% | 100% | 100% | 102% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 33% | 100% | 87% | 9.7% | 2.1% |
