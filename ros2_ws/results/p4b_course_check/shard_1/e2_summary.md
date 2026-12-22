# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 16:43:05; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_D_fixed_ripple | 68 | 1/1 (100%) | 0 | 66.5 ± 0.0 | 98 ± 0 | -17.9 ± 0.0 | -4.9 ± 0.0 | 57.3 ± 0.0 | -109.7 ± 0.0 | 3.48 ± 0.00 | 2.96 ± 0.00 | 4.29 ± 0.00 | 5.11 ± 0.00 | 1.27 ± 0.00 | 1.03 ± 0.00 | 6.94 ± 0.00 | -101.5 ± 0.0 |
| e01_course_E_fixed_ripple | 68 | 1/1 (100%) | 0 | 60.6 ± 0.0 | 90 ± 0 | -75.3 ± 0.0 | -8.8 ± 0.0 | 61.4 ± 0.0 | -245.7 ± 0.0 | 3.44 ± 0.00 | 2.98 ± 0.00 | 4.77 ± 0.00 | 4.94 ± 0.00 | 1.40 ± 0.00 | 1.76 ± 0.00 | 8.86 ± 0.00 | 35.2 ± 0.0 |
| e02_course_F_fixed_ripple | 68 | 1/1 (100%) | 0 | 62.3 ± 0.0 | 92 ± 0 | -18.9 ± 0.0 | -7.8 ± 0.0 | 72.2 ± 0.0 | -283.7 ± 0.0 | 3.76 ± 0.00 | 2.90 ± 0.00 | 4.45 ± 0.00 | 5.38 ± 0.00 | 1.45 ± 0.00 | 1.27 ± 0.00 | 7.30 ± 0.00 | -116.1 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_D_fixed_ripple | 75% | 77% | 100% | 102% | 104% | 102% |
| e01_course_E_fixed_ripple | 91% | 107% | 100% | 101% | 106% | 102% |
| e02_course_F_fixed_ripple | 58% | 86% | 100% | 101% | 103% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_D_fixed_ripple | 33% | 100% | 84% | 10.9% | 1.6% |
| e01_course_E_fixed_ripple | 35% | 100% | 86% | 10.4% | 1.7% |
| e02_course_F_fixed_ripple | 41% | 100% | 83% | 10.2% | 0.8% |
