# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 17:52:45; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.52, 'ripple': 2.08, 'wave': 3.84}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.9 ± 0.2 | 103 ± 1 | 74.9 ± 0.1 | 78.0 ± 0.2 | 116.6 ± 0.5 | 67.9 ± 0.1 | 3.80 ± 0.02 | 3.03 ± 0.00 | 4.06 ± 0.16 | 2.72 ± 0.12 | 0.95 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 3.4 ± 1.4 |
| tripod_max | 100 | 3/3 (100%) | 0 | 100.9 ± 0.1 | 101 ± 0 | 72.1 ± 0.2 | 75.0 ± 0.3 | 106.2 ± 1.5 | 67.6 ± 0.1 | 3.52 ± 0.05 | 3.09 ± 0.03 | 4.26 ± 0.10 | 2.75 ± 0.26 | 0.96 ± 0.00 | 0.01 ± 0.00 | 0.00 ± 0.00 | 2.0 ± 3.6 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.6 ± 0.0 | 105 ± 0 | 100.9 ± 0.2 | 103.7 ± 0.2 | 120.4 ± 0.3 | -3.2 ± 0.2 | 4.51 ± 0.01 | 3.46 ± 0.01 | 1.94 ± 0.02 | 3.53 ± 0.05 | 1.05 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.2 ± 1.1 |
| ripple_max | 57 | 3/3 (100%) | 0 | 59.9 ± 0.0 | 105 ± 0 | 98.2 ± 0.1 | 101.0 ± 0.1 | 116.1 ± 0.2 | -6.7 ± 1.4 | 4.26 ± 0.00 | 2.95 ± 0.01 | 1.60 ± 0.06 | 2.91 ± 0.14 | 0.98 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.00 | 0.7 ± 1.3 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 18% | 11% | 20% | 68% | 100% | 100% |
| tripod_max | 63% | 43% | 64% | 81% | 100% | 99% |
| ripple_common | 29% | 17% | 37% | 66% | 100% | 100% |
| ripple_max | 52% | 48% | 62% | 64% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 43% | 66% | 61% | 0.1% | 0.0% |
| tripod_max | 43% | 67% | 60% | 0.2% | 0.1% |
| ripple_common | 23% | 100% | 98% | 11.9% | 6.7% |
| ripple_max | 28% | 100% | 80% | 9.5% | 0.0% |
