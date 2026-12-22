# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 16:42:48; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_D_fixed_tripod | 127 | 1/1 (100%) | 0 | 113.8 ± 0.0 | 89 ± 0 | -83.5 ± 0.0 | -3.6 ± 0.0 | 82.6 ± 0.0 | -85.8 ± 0.0 | 3.26 ± 0.00 | 2.99 ± 0.00 | 6.30 ± 0.00 | 5.21 ± 0.00 | 1.44 ± 0.00 | 0.96 ± 0.00 | 6.65 ± 0.00 | -77.2 ± 0.0 |
| e01_course_E_fixed_tripod | 127 | 0/1 (0%) | 0 | 0.4 ± 0.0 | 0 ± 0 | -17.0 ± 0.0 | -8.6 ± 0.0 | 66.8 ± 0.0 | -159.0 ± 0.0 | 3.53 ± 0.00 | 2.93 ± 0.00 | 31.54 ± 0.00 | 29.94 ± 0.00 | 57.86 ± 0.00 | 3.64 ± 0.00 | 7.48 ± 0.00 | 141.2 ± 0.0 |
| e02_course_F_fixed_tripod | 127 | 1/1 (100%) | 0 | 115.5 ± 0.0 | 91 ± 0 | -9.6 ± 0.0 | -2.1 ± 0.0 | 101.5 ± 0.0 | -77.9 ± 0.0 | 3.82 ± 0.00 | 2.95 ± 0.00 | 7.86 ± 0.00 | 7.93 ± 0.00 | 1.42 ± 0.00 | 1.23 ± 0.00 | 7.05 ± 0.00 | -70.3 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_D_fixed_tripod | 42% | 87% | 100% | 101% | 104% | 103% |
| e01_course_E_fixed_tripod | 100% | 163% | 125% | 102% | 154% | 104% |
| e02_course_F_fixed_tripod | 58% | 97% | 100% | 102% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_D_fixed_tripod | 46% | 100% | 91% | 5.9% | 3.0% |
| e01_course_E_fixed_tripod | 53% | 101% | 100% | 9.1% | 13.6% |
| e02_course_F_fixed_tripod | 54% | 99% | 83% | 5.4% | 2.0% |
