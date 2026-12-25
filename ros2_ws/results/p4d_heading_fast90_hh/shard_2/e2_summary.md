# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:06:23; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 127 | 5/5 (100%) | 0 | 106.9 ± 1.3 | 84 ± 1 | -86.3 ± 10.5 | -6.1 ± 0.5 | 80.3 ± 2.6 | -251.3 ± 53.4 | 3.30 ± 0.03 | 2.98 ± 0.03 | 7.37 ± 0.39 | 6.42 ± 0.55 | 1.56 ± 0.03 | 1.27 ± 0.05 | 6.11 ± 0.03 | -108.9 ± 85.3 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 70% | 175% | 114% | 102% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e01_course_H_fixed_tripod | 50% | 99% | 95% | 5.8% | 4.2% |
