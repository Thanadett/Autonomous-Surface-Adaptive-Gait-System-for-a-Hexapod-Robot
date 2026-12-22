# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 14:49:50; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e01_course_B_fixed_tripod | 127 | 1/1 (100%) | 0 | 113.7 ± 0.0 | 89 ± 0 | -87.8 ± 0.0 | -5.7 ± 0.0 | 80.2 ± 0.0 | -130.2 ± 0.0 | 3.28 ± 0.00 | 2.94 ± 0.00 | 5.77 ± 0.00 | 4.46 ± 0.00 | 1.33 ± 0.00 | 1.04 ± 0.00 | 7.73 ± 0.00 | 233.9 ± 0.0 |
| e02_course_C_fixed_ripple | 68 | 1/1 (100%) | 0 | 65.2 ± 0.0 | 96 ± 0 | -19.9 ± 0.0 | -3.4 ± 0.0 | 86.5 ± 0.0 | -111.7 ± 0.0 | 4.03 ± 0.00 | 3.01 ± 0.00 | 7.07 ± 0.00 | 8.29 ± 0.00 | 1.37 ± 0.00 | 1.38 ± 0.00 | 10.14 ± 0.00 | -3.7 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e01_course_B_fixed_tripod | 56% | 89% | 100% | 101% | 103% | 103% |
| e02_course_C_fixed_ripple | 52% | 94% | 100% | 102% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e01_course_B_fixed_tripod | 48% | 99% | 90% | 5.7% | 3.0% |
| e02_course_C_fixed_ripple | 40% | 100% | 83% | 8.5% | 1.3% |
