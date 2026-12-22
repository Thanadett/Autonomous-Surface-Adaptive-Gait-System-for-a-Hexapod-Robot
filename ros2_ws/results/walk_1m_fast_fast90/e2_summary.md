# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 17:52:38; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.9 ± 0.1 | 103 ± 0 | 83.5 ± 0.1 | 86.3 ± 0.1 | 122.3 ± 0.3 | 78.1 ± 0.0 | 3.73 ± 0.01 | 3.04 ± 0.01 | 3.37 ± 0.02 | 2.41 ± 0.03 | 1.04 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.0 ± 1.3 |
| tripod_max | 142 | 3/3 (100%) | 0 | 145.4 ± 0.1 | 102 ± 0 | 73.4 ± 0.4 | 77.0 ± 0.3 | 112.8 ± 1.3 | 67.1 ± 0.1 | 3.61 ± 0.04 | 3.12 ± 0.03 | 4.70 ± 0.07 | 3.05 ± 0.15 | 1.04 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 4.7 ± 0.3 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.4 ± 0.0 | 105 ± 0 | 102.8 ± 0.0 | 105.9 ± 0.3 | 123.9 ± 0.3 | 1.3 ± 0.1 | 4.41 ± 0.00 | 3.77 ± 0.01 | 1.60 ± 0.01 | 2.13 ± 0.10 | 0.99 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.5 ± 1.0 |
| ripple_max | 79 | 3/3 (100%) | 0 | 83.0 ± 0.0 | 105 ± 0 | 102.4 ± 0.1 | 106.0 ± 0.1 | 123.5 ± 0.1 | -7.2 ± 0.3 | 4.39 ± 0.00 | 3.70 ± 0.02 | 2.08 ± 0.13 | 3.14 ± 0.15 | 1.08 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.0 ± 0.6 |
| wave_common | 30 | 3/3 (100%) | 0 | 31.3 ± 0.0 | 104 ± 0 | 117.5 ± 0.1 | 119.8 ± 0.3 | 148.7 ± 1.4 | 2.1 ± 0.3 | 5.18 ± 0.03 | 4.32 ± 0.01 | 1.07 ± 0.02 | 1.08 ± 0.03 | 1.02 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | 2.5 ± 1.2 |
| wave_max | 34 | 3/3 (100%) | 0 | 35.5 ± 0.0 | 104 ± 0 | 117.4 ± 0.0 | 119.9 ± 0.1 | 148.7 ± 0.2 | -0.6 ± 5.8 | 5.19 ± 0.00 | 4.29 ± 0.03 | 1.15 ± 0.04 | 1.15 ± 0.04 | 1.03 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | 4.3 ± 1.7 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 19% | 19% | 26% | 75% | 100% | 100% |
| tripod_max | 53% | 71% | 97% | 101% | 101% | 99% |
| ripple_common | 27% | 31% | 41% | 86% | 100% | 100% |
| ripple_max | 77% | 78% | 100% | 88% | 101% | 101% |
| wave_common | 58% | 76% | 95% | 98% | 100% | 100% |
| wave_max | 64% | 83% | 100% | 70% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 46% | 68% | 62% | 0.0% | 0.0% |
| tripod_max | 46% | 72% | 61% | 0.4% | 0.1% |
| ripple_common | 41% | 99% | 88% | 5.7% | 1.7% |
| ripple_max | 33% | 100% | 91% | 10.8% | 1.8% |
| wave_common | 32% | 99% | 90% | 5.7% | 2.9% |
| wave_max | 33% | 99% | 91% | 6.0% | 3.2% |
