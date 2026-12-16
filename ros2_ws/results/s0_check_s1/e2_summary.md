# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-15 17:39:44; seed 2; course 0.3 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 25 | 1/1 (100%) | 0 | 25.7 ± 0.0 | 103 ± 0 | 99.3 ± 0.0 | 99.8 ± 0.0 | 130.8 ± 0.0 | 98.0 ± 0.0 | 3.89 ± 0.00 | 3.16 ± 0.00 | 0.74 ± 0.00 | 0.62 ± 0.00 | 1.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.2 ± 0.0 |
| wave_common_max | 25 | 1/1 (100%) | 0 | 26.2 ± 0.0 | 105 ± 0 | 109.4 ± 0.0 | 110.5 ± 0.0 | 144.6 ± 0.0 | -6.0 ± 0.0 | 5.25 ± 0.00 | 4.19 ± 0.00 | 0.67 ± 0.00 | 0.78 ± 0.00 | 0.83 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.7 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 13% | 25% | 22% | 45% | 74% | 71% |
| wave_common_max | 49% | 36% | 54% | 84% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 45% | 70% | 68% | 0.0% | 0.0% |
| wave_common_max | 25% | 100% | 90% | 8.4% | 1.4% |
