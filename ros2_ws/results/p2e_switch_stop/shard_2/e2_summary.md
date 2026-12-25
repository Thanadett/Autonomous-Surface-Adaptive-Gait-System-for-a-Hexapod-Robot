# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 06:23:53; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_after | 66 | 5/5 (100%) | 0 | 67.9 ± 5.4 | 102 ± 8 | -19.5 ± 0.6 | -5.9 ± 3.9 | 74.2 ± 3.4 | -271.1 ± 28.4 | 3.48 ± 0.07 | 2.88 ± 0.03 | 5.02 ± 1.70 | 5.04 ± 1.76 | 1.48 ± 0.30 | 0.88 ± 0.17 | 1.47 ± 0.17 | 145.2 ± 209.4 |
| x_rough_flat_at | 66 | 5/5 (100%) | 0 | 76.3 ± 0.7 | 115 ± 1 | -76.6 ± 33.9 | -5.5 ± 1.6 | 69.6 ± 3.7 | -263.4 ± 27.2 | 3.47 ± 0.05 | 2.87 ± 0.05 | 4.74 ± 0.33 | 4.73 ± 0.25 | 1.59 ± 0.09 | 1.03 ± 0.03 | 1.82 ± 0.13 | -19.4 ± 138.1 |
| x_flat_up20_before | 66 | 5/5 (100%) | 0 | 65.3 ± 0.8 | 98 ± 1 | -22.6 ± 6.5 | 2.1 ± 0.8 | 80.6 ± 1.0 | -282.6 ± 19.3 | 3.70 ± 0.02 | 3.12 ± 0.07 | 5.78 ± 0.72 | 6.16 ± 0.79 | 1.18 ± 0.01 | 1.48 ± 0.08 | 14.35 ± 0.11 | 12.9 ± 18.6 |
| x_flat_up20_all | 66 | 5/5 (100%) | 0 | 64.2 ± 0.1 | 97 ± 0 | -14.9 ± 7.7 | 2.7 ± 0.5 | 81.1 ± 0.9 | -296.3 ± 17.7 | 3.76 ± 0.00 | 3.23 ± 0.05 | 4.76 ± 0.81 | 5.36 ± 0.99 | 1.18 ± 0.02 | 1.44 ± 0.05 | 14.23 ± 0.05 | -0.3 ± 12.0 |
| x_down20_flat_none | 66 | 5/5 (100%) | 0 | 66.9 ± 0.1 | 101 ± 0 | -10.5 ± 7.2 | 14.4 ± 9.3 | 121.0 ± 4.5 | -231.3 ± 120.5 | 4.61 ± 0.06 | 3.22 ± 0.08 | 4.40 ± 1.37 | 5.40 ± 1.53 | 1.26 ± 0.01 | 1.34 ± 0.06 | 12.13 ± 0.06 | -3.0 ± 7.4 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_after | 102% | 96% | 100% | 105% | 105% | 104% |
| x_rough_flat_at | 100% | 190% | 146% | 102% | 507% | 103% |
| x_flat_up20_before | 69% | 99% | 100% | 101% | 105% | 102% |
| x_flat_up20_all | 78% | 92% | 100% | 101% | 105% | 101% |
| x_down20_flat_none | 56% | 100% | 100% | 101% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_after | 49% | 100% | 83% | 8.0% | 2.3% |
| x_rough_flat_at | 52% | 100% | 90% | 11.1% | 3.4% |
| x_flat_up20_before | 29% | 87% | 79% | 1.2% | 1.2% |
| x_flat_up20_all | 25% | 91% | 83% | 2.5% | 1.5% |
| x_down20_flat_none | 39% | 100% | 84% | 6.4% | 0.8% |
