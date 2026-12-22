# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 16:07:33; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.8 ± 0.0 | 103 ± 0 | 98.4 ± 0.1 | 99.0 ± 0.1 | 127.3 ± 0.1 | 97.0 ± 0.0 | 3.79 ± 0.00 | 3.16 ± 0.00 | 0.90 ± 0.02 | 0.63 ± 0.04 | 1.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.2 ± 1.0 |
| tripod_max | 100 | 3/3 (100%) | 0 | 102.8 ± 0.0 | 103 ± 0 | 85.6 ± 0.1 | 87.3 ± 0.2 | 116.0 ± 1.0 | 82.3 ± 0.2 | 3.61 ± 0.03 | 3.15 ± 0.00 | 2.94 ± 0.08 | 2.35 ± 0.14 | 1.02 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.9 ± 2.3 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.5 ± 0.0 | 105 ± 0 | 102.9 ± 0.2 | 103.7 ± 0.1 | 116.2 ± 0.1 | -3.0 ± 0.1 | 4.50 ± 0.01 | 3.59 ± 0.01 | 0.56 ± 0.01 | 0.72 ± 0.03 | 1.01 ± 0.01 | 0.01 ± 0.00 | 0.01 ± 0.00 | 1.1 ± 0.5 |
| ripple_max | 57 | 3/3 (100%) | 0 | 59.9 ± 0.0 | 105 ± 0 | 101.1 ± 0.2 | 102.7 ± 0.2 | 115.6 ± 0.1 | -4.9 ± 0.1 | 4.36 ± 0.02 | 3.62 ± 0.02 | 1.09 ± 0.04 | 1.49 ± 0.06 | 1.02 ± 0.01 | 0.01 ± 0.00 | 0.01 ± 0.00 | 1.1 ± 1.5 |
| wave_common | 30 | 3/3 (100%) | 0 | 26.2 ± 0.0 | 87 ± 0 | 109.4 ± 0.2 | 110.6 ± 0.1 | 144.8 ± 0.2 | -3.5 ± 0.3 | 5.25 ± 0.00 | 4.17 ± 0.02 | 0.70 ± 0.01 | 0.84 ± 0.02 | 0.90 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 3.8 ± 0.9 |
| wave_max | 25 | 3/3 (100%) | 0 | 26.2 ± 0.0 | 105 ± 0 | 109.5 ± 0.1 | 110.8 ± 0.2 | 147.5 ± 1.2 | -3.3 ± 0.0 | 5.29 ± 0.02 | 4.18 ± 0.03 | 0.73 ± 0.03 | 0.84 ± 0.01 | 0.89 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 4.6 ± 2.7 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 17% | 31% | 27% | 69% | 100% | 90% |
| tripod_max | 54% | 57% | 68% | 68% | 100% | 99% |
| ripple_common | 29% | 37% | 38% | 81% | 100% | 100% |
| ripple_max | 53% | 61% | 68% | 101% | 100% | 100% |
| wave_common | 50% | 43% | 58% | 81% | 100% | 100% |
| wave_max | 51% | 37% | 55% | 83% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 45% | 70% | 68% | 0.0% | 0.0% |
| tripod_max | 44% | 64% | 62% | 0.1% | 0.0% |
| ripple_common | 28% | 100% | 86% | 12.0% | 3.1% |
| ripple_max | 41% | 100% | 84% | 9.9% | 1.0% |
| wave_common | 26% | 100% | 94% | 7.0% | 2.2% |
| wave_max | 26% | 100% | 94% | 6.7% | 3.1% |
