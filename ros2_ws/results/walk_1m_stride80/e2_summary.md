# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 16:07:37; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.52, 'ripple': 2.08, 'wave': 3.84}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_common | 30 | 3/3 (100%) | 0 | 30.9 ± 0.1 | 103 ± 0 | 74.8 ± 0.1 | 77.7 ± 0.2 | 116.3 ± 0.8 | 68.0 ± 0.1 | 3.79 ± 0.02 | 3.02 ± 0.00 | 4.07 ± 0.16 | 2.71 ± 0.14 | 0.95 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.7 ± 2.9 |
| tripod_max | 100 | 3/3 (100%) | 0 | 102.9 ± 0.0 | 103 ± 0 | 73.8 ± 0.1 | 75.8 ± 0.8 | 109.9 ± 0.9 | 68.1 ± 0.5 | 3.62 ± 0.02 | 3.09 ± 0.02 | 4.46 ± 0.16 | 3.05 ± 0.39 | 0.98 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | -1.0 ± 2.2 |
| ripple_common | 30 | 3/3 (100%) | 0 | 31.5 ± 0.0 | 105 ± 0 | 101.1 ± 0.1 | 103.8 ± 0.1 | 120.7 ± 0.3 | 1.3 ± 0.2 | 4.53 ± 0.00 | 3.78 ± 0.01 | 1.66 ± 0.06 | 2.19 ± 0.10 | 0.88 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.3 ± 0.7 |
| ripple_max | 57 | 3/3 (100%) | 0 | 60.0 ± 0.0 | 105 ± 0 | 99.6 ± 0.2 | 102.4 ± 0.1 | 118.6 ± 0.1 | -4.7 ± 1.4 | 4.39 ± 0.01 | 3.73 ± 0.01 | 1.87 ± 0.04 | 2.81 ± 0.08 | 0.95 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.7 ± 0.4 |
| wave_common | 30 | 3/3 (100%) | 0 | 26.1 ± 0.0 | 87 ± 0 | 112.8 ± 0.1 | 114.8 ± 0.1 | 146.2 ± 0.2 | 1.2 ± 0.1 | 5.25 ± 0.00 | 4.27 ± 0.01 | 0.95 ± 0.00 | 0.95 ± 0.04 | 0.89 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.3 ± 0.9 |
| wave_max | 25 | 3/3 (100%) | 0 | 26.1 ± 0.0 | 105 ± 0 | 113.0 ± 0.1 | 115.0 ± 0.1 | 147.9 ± 0.2 | 1.8 ± 0.7 | 5.28 ± 0.00 | 4.29 ± 0.02 | 0.93 ± 0.02 | 0.94 ± 0.04 | 0.88 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 4.1 ± 0.2 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_common | 17% | 11% | 19% | 69% | 100% | 100% |
| tripod_max | 59% | 43% | 64% | 101% | 100% | 100% |
| ripple_common | 28% | 18% | 31% | 82% | 100% | 100% |
| ripple_max | 53% | 45% | 65% | 81% | 100% | 100% |
| wave_common | 52% | 33% | 58% | 87% | 100% | 100% |
| wave_max | 52% | 30% | 54% | 86% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_common | 43% | 66% | 61% | 0.1% | 0.0% |
| tripod_max | 43% | 66% | 60% | 0.2% | 0.0% |
| ripple_common | 39% | 99% | 87% | 5.7% | 1.6% |
| ripple_max | 36% | 100% | 86% | 9.7% | 1.2% |
| wave_common | 29% | 99% | 91% | 5.6% | 2.3% |
| wave_max | 29% | 97% | 93% | 4.8% | 2.5% |
