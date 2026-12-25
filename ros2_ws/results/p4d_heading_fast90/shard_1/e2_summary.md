# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:21:08; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 68 | 5/5 (100%) | 0 | 64.0 ± 0.7 | 95 ± 1 | -68.5 ± 88.8 | -5.8 ± 1.1 | 55.4 ± 2.5 | -276.0 ± 21.1 | 3.44 ± 0.03 | 2.90 ± 0.03 | 4.68 ± 0.37 | 5.40 ± 0.39 | 1.36 ± 0.04 | 1.28 ± 0.09 | 8.32 ± 0.09 | -57.5 ± 83.3 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 74% | 100% | 100% | 102% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_G_fixed_ripple | 31% | 100% | 86% | 10.2% | 2.1% |
