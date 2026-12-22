# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 17:06:01; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.9, 'ripple': 2.6, 'wave': 4.8}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.9 ± 0.2 | 103 ± 1 | 67.5 ± 0.1 | 71.1 ± 0.1 | 112.8 ± 1.0 | 59.2 ± 0.0 | 3.80 ± 0.03 | 3.02 ± 0.00 | 4.89 ± 0.35 | 3.16 ± 0.03 | 0.94 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.2 ± 3.2 |
| tripod_max | 100 | 3/3 (100%) | 0 | 102.8 ± 0.0 | 103 ± 0 | 65.8 ± 0.4 | 68.6 ± 0.4 | 105.2 ± 1.2 | 59.3 ± 0.6 | 3.61 ± 0.04 | 3.06 ± 0.00 | 5.05 ± 0.10 | 3.33 ± 0.19 | 0.97 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.3 ± 3.5 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.5 ± 0.0 | 105 ± 0 | 100.6 ± 0.1 | 104.0 ± 0.2 | 122.4 ± 0.2 | 1.4 ± 0.1 | 4.54 ± 0.00 | 3.78 ± 0.02 | 1.66 ± 0.06 | 2.20 ± 0.12 | 0.87 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | -0.5 ± 1.2 |
| ripple_max | 57 | 3/3 (100%) | 0 | 60.0 ± 0.0 | 105 ± 0 | 98.7 ± 0.1 | 102.4 ± 0.2 | 120.3 ± 0.2 | -0.7 ± 3.2 | 4.40 ± 0.01 | 3.77 ± 0.01 | 2.53 ± 0.12 | 3.92 ± 0.05 | 0.95 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 2.9 ± 0.3 |
| wave_common | 30 | 3/3 (100%) | 0 | 26.1 ± 0.0 | 87 ± 0 | 115.3 ± 0.1 | 117.6 ± 0.1 | 147.6 ± 0.7 | 1.4 ± 0.4 | 5.27 ± 0.01 | 4.32 ± 0.02 | 1.02 ± 0.03 | 0.98 ± 0.02 | 0.91 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.8 ± 4.2 |
| wave_max | 25 | 3/3 (100%) | 0 | 26.1 ± 0.0 | 104 ± 0 | 115.5 ± 0.1 | 117.9 ± 0.2 | 149.1 ± 0.9 | 2.0 ± 0.9 | 5.29 ± 0.01 | 4.32 ± 0.01 | 1.04 ± 0.05 | 0.95 ± 0.03 | 0.89 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 6.3 ± 1.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 17% | 10% | 20% | 69% | 100% | 100% |
| tripod_max | 55% | 39% | 63% | 75% | 100% | 100% |
| ripple_common | 28% | 16% | 30% | 61% | 100% | 100% |
| ripple_max | 52% | 40% | 61% | 82% | 100% | 100% |
| wave_common | 51% | 33% | 56% | 89% | 100% | 100% |
| wave_max | 51% | 28% | 54% | 89% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 43% | 69% | 63% | 0.0% | 0.0% |
| tripod_max | 43% | 69% | 62% | 0.1% | 0.1% |
| ripple_common | 37% | 98% | 85% | 5.4% | 1.1% |
| ripple_max | 37% | 100% | 86% | 7.1% | 1.3% |
| wave_common | 32% | 98% | 91% | 4.9% | 2.0% |
| wave_max | 33% | 97% | 91% | 4.3% | 2.3% |
