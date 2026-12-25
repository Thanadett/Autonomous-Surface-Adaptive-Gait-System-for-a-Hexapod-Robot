# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 06:24:10; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_none | 66 | 5/5 (100%) | 0 | 109.0 ± 8.2 | 164 ± 12 | -55.6 ± 70.9 | -0.6 ± 1.3 | 89.4 ± 3.6 | -287.9 ± 26.1 | 3.41 ± 0.08 | 2.99 ± 0.08 | 7.05 ± 1.69 | 6.19 ± 1.55 | 1.54 ± 0.23 | 0.93 ± 0.12 | 1.39 ± 0.21 | 14.2 ± 263.9 |
| x_rough_flat_after | 66 | 5/5 (100%) | 0 | 70.2 ± 1.4 | 106 ± 2 | -59.2 ± 91.5 | -4.8 ± 1.9 | 68.7 ± 3.0 | -273.8 ± 25.4 | 3.45 ± 0.08 | 2.88 ± 0.06 | 5.17 ± 0.42 | 5.16 ± 0.61 | 1.65 ± 0.09 | 1.02 ± 0.04 | 2.16 ± 0.08 | 186.7 ± 137.3 |
| x_flat_up20_at | 66 | 5/5 (100%) | 0 | 67.2 ± 0.7 | 101 ± 1 | -24.8 ± 8.7 | 1.1 ± 0.8 | 79.4 ± 1.8 | -293.4 ± 17.4 | 3.64 ± 0.02 | 3.14 ± 0.02 | 5.66 ± 0.70 | 5.92 ± 0.73 | 1.24 ± 0.02 | 1.45 ± 0.10 | 14.57 ± 0.08 | 8.5 ± 26.5 |
| x_down20_flat_before | 66 | 5/5 (100%) | 0 | 94.1 ± 0.5 | 142 ± 1 | -8.1 ± 0.3 | 73.8 ± 1.0 | 122.0 ± 1.7 | -296.5 ± 18.8 | 4.46 ± 0.03 | 3.11 ± 0.03 | 6.01 ± 0.91 | 6.61 ± 0.98 | 1.28 ± 0.00 | 1.18 ± 0.07 | 13.60 ± 0.07 | -7.1 ± 11.0 |
| x_down20_flat_all | 66 | 5/5 (100%) | 0 | 122.2 ± 0.1 | 184 ± 0 | -8.2 ± 1.2 | 73.3 ± 1.6 | 120.9 ± 1.6 | -291.3 ± 27.5 | 4.27 ± 0.03 | 2.92 ± 0.05 | 6.81 ± 0.84 | 7.01 ± 0.98 | 1.27 ± 0.01 | 1.34 ± 0.04 | 11.81 ± 0.06 | 0.8 ± 7.3 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_none | 103% | 149% | 127% | 105% | 105% | 103% |
| x_rough_flat_after | 100% | 100% | 100% | 102% | 105% | 104% |
| x_flat_up20_at | 75% | 100% | 100% | 102% | 105% | 102% |
| x_down20_flat_before | 57% | 93% | 100% | 102% | 105% | 103% |
| x_down20_flat_all | 59% | 105% | 100% | 101% | 105% | 101% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_none | 54% | 98% | 95% | 6.5% | 4.9% |
| x_rough_flat_after | 49% | 100% | 89% | 10.8% | 3.2% |
| x_flat_up20_at | 28% | 90% | 83% | 2.4% | 1.9% |
| x_down20_flat_before | 50% | 86% | 78% | 1.7% | 0.9% |
| x_down20_flat_all | 53% | 77% | 66% | 2.0% | 1.2% |
