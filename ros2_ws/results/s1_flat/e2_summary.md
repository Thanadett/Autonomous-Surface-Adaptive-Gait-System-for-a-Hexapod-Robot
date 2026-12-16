# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-16 15:02:17; seed 2; course 2.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 25 | 3/3 (100%) | 0 | 25.7 ± 0.0 | 103 ± 0 | 99.3 ± 0.0 | 99.8 ± 0.1 | 130.7 ± 0.5 | 98.0 ± 0.0 | 3.88 ± 0.01 | 3.15 ± 0.01 | 0.75 ± 0.01 | 0.57 ± 0.01 | 1.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.2 ± 0.3 |
| tripod_max | 100 | 3/3 (100%) | 0 | 102.8 ± 0.0 | 103 ± 0 | 85.5 ± 0.1 | 87.0 ± 0.1 | 115.1 ± 0.2 | 82.3 ± 0.1 | 3.59 ± 0.01 | 3.15 ± 0.01 | 2.95 ± 0.01 | 2.06 ± 0.10 | 1.02 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 4.4 ± 0.5 |
| ripple_common | 25 | 3/3 (100%) | 0 | 26.2 ± 0.0 | 105 ± 0 | 103.2 ± 0.1 | 103.8 ± 0.1 | 116.9 ± 0.4 | -2.7 ± 0.1 | 4.57 ± 0.01 | 3.54 ± 0.02 | 0.44 ± 0.02 | 0.60 ± 0.01 | 1.02 ± 0.01 | 0.01 ± 0.00 | 0.00 ± 0.00 | 4.2 ± 7.3 |
| ripple_max | 57 | 3/3 (100%) | 0 | 59.9 ± 0.0 | 105 ± 0 | 101.2 ± 0.2 | 102.8 ± 0.1 | 115.7 ± 0.2 | -4.5 ± 0.2 | 4.36 ± 0.00 | 3.61 ± 0.02 | 1.05 ± 0.03 | 1.44 ± 0.03 | 1.02 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.00 | 4.4 ± 5.8 |
| wave_common_max | 25 | 3/3 (100%) | 0 | 26.2 ± 0.0 | 105 ± 0 | 109.4 ± 0.0 | 110.6 ± 0.1 | 144.7 ± 0.3 | -3.7 ± 0.0 | 5.25 ± 0.00 | 4.15 ± 0.04 | 0.73 ± 0.03 | 0.81 ± 0.02 | 0.85 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 10.1 ± 2.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 13% | 25% | 22% | 79% | 100% | 87% |
| tripod_max | 54% | 56% | 66% | 101% | 100% | 100% |
| ripple_common | 23% | 29% | 30% | 94% | 100% | 100% |
| ripple_max | 51% | 60% | 66% | 86% | 100% | 100% |
| wave_common_max | 49% | 36% | 54% | 84% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 44% | 70% | 68% | 0.2% | 0.0% |
| tripod_max | 44% | 64% | 62% | 0.2% | 0.1% |
| ripple_common | 28% | 100% | 85% | 11.3% | 2.8% |
| ripple_max | 41% | 100% | 84% | 9.7% | 1.7% |
| wave_common_max | 26% | 100% | 93% | 7.8% | 2.2% |
