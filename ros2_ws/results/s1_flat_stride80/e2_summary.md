# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 16:04:14; seed 2; course 2.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.52, 'ripple': 2.08, 'wave': 3.84}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 25 | 1/1 (100%) | 0 | 25.7 ± 0.0 | 103 ± 0 | 80.3 ± 0.0 | 82.8 ± 0.0 | 121.7 ± 0.0 | 73.9 ± 0.0 | 3.87 ± 0.00 | 3.02 ± 0.00 | 3.67 ± 0.00 | 2.50 ± 0.00 | 0.95 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 6.0 ± 0.0 |
| tripod_max | 100 | 1/1 (100%) | 0 | 102.9 ± 0.0 | 103 ± 0 | 74.1 ± 0.0 | 76.1 ± 0.0 | 111.1 ± 0.0 | 67.9 ± 0.0 | 3.65 ± 0.00 | 3.08 ± 0.00 | 4.46 ± 0.00 | 2.98 ± 0.00 | 0.98 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 9.2 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 14% | 8% | 15% | 68% | 100% | 100% |
| tripod_max | 54% | 42% | 63% | 45% | 86% | 75% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 43% | 64% | 60% | 0.0% | 0.0% |
| tripod_max | 43% | 66% | 60% | 0.0% | 0.0% |
