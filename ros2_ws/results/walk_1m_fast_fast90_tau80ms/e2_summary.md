# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 17:52:41; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.8 ± 0.1 | 103 ± 0 | 83.4 ± 0.1 | 86.4 ± 0.1 | 121.8 ± 0.1 | 77.9 ± 0.0 | 3.72 ± 0.00 | 3.05 ± 0.01 | 3.42 ± 0.07 | 2.34 ± 0.04 | 1.03 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.7 ± 1.6 |
| tripod_max | 142 | 3/3 (100%) | 0 | 138.5 ± 0.1 | 98 ± 0 | 72.3 ± 0.5 | 76.0 ± 0.2 | 108.7 ± 0.8 | 68.0 ± 0.1 | 3.49 ± 0.02 | 3.14 ± 0.03 | 4.38 ± 0.17 | 3.16 ± 0.38 | 1.02 ± 0.01 | 0.02 ± 0.00 | 0.00 ± 0.00 | 2.8 ± 2.1 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.6 ± 0.0 | 105 ± 0 | 102.4 ± 0.2 | 105.5 ± 0.1 | 123.2 ± 0.2 | -5.5 ± 1.6 | 4.38 ± 0.00 | 3.48 ± 0.02 | 2.14 ± 0.03 | 3.83 ± 0.05 | 1.17 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.9 ± 0.7 |
| ripple_max | 79 | 3/3 (100%) | 0 | 82.7 ± 0.0 | 105 ± 0 | 100.4 ± 0.4 | 103.5 ± 0.4 | 119.6 ± 0.2 | -9.3 ± 2.2 | 4.19 ± 0.02 | 2.88 ± 0.00 | 1.76 ± 0.04 | 3.20 ± 0.06 | 0.99 ± 0.01 | 0.02 ± 0.00 | 0.01 ± 0.00 | 0.9 ± 0.2 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 11% | 13% | 19% | 74% | 100% | 100% |
| tripod_max | 46% | 52% | 75% | 84% | 100% | 99% |
| ripple_common | 21% | 27% | 37% | 72% | 100% | 100% |
| ripple_max | 47% | 60% | 78% | 74% | 100% | 99% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 46% | 68% | 62% | 0.0% | 0.0% |
| tripod_max | 46% | 72% | 61% | 0.3% | 0.1% |
| ripple_common | 24% | 100% | 99% | 8.3% | 5.9% |
| ripple_max | 40% | 100% | 76% | 7.7% | 0.0% |
