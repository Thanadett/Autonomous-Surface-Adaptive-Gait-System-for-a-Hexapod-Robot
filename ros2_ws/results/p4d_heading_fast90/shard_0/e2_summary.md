# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-25 15:20:52; seed 2; course 2.12 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 127 | 1/5 (20%) | 1 (height) | 61.3 ± 24.7 | 48 ± 19 | -124.0 ± 94.5 | -4.9 ± 1.9 | 63.9 ± 11.2 | -246.6 ± 43.8 | 3.29 ± 0.03 | 2.84 ± 0.07 | 14.23 ± 4.49 | 13.17 ± 4.50 | 3.63 ± 1.09 | 2.28 ± 0.83 | 4.90 ± 1.79 | 708.9 ± 309.0 |
| e01_course_H_fixed_ripple | 68 | 5/5 (100%) | 0 | 63.2 ± 1.3 | 94 ± 2 | -65.2 ± 32.6 | -7.3 ± 1.8 | 64.7 ± 2.4 | -236.9 ± 79.2 | 3.48 ± 0.03 | 2.99 ± 0.03 | 4.00 ± 0.13 | 4.23 ± 0.20 | 1.31 ± 0.03 | 1.21 ± 0.10 | 6.41 ± 0.05 | 29.7 ± 80.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 101% | 128% | 100% | 353% | 106% | 105% |
| e01_course_H_fixed_ripple | 100% | 218% | 153% | 102% | 291% | 105% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| e00_course_G_fixed_tripod | 65% | 100% | 100% | 7.8% | 10.5% |
| e01_course_H_fixed_ripple | 38% | 100% | 85% | 10.4% | 1.7% |
