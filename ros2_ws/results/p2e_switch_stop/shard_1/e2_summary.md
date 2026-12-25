# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 06:23:36; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_at | 66 | 5/5 (100%) | 0 | 66.7 ± 3.2 | 101 ± 5 | -37.6 ± 39.8 | -5.7 ± 2.6 | 69.5 ± 6.4 | -263.7 ± 19.5 | 3.48 ± 0.10 | 2.82 ± 0.08 | 5.26 ± 1.80 | 5.29 ± 1.80 | 1.33 ± 0.12 | 0.85 ± 0.04 | 1.53 ± 0.14 | -26.5 ± 186.0 |
| x_rough_flat_before | 66 | 5/5 (100%) | 0 | 77.3 ± 2.3 | 117 ± 3 | -31.8 ± 33.9 | -2.9 ± 1.5 | 82.3 ± 3.0 | -262.4 ± 16.2 | 3.53 ± 0.04 | 2.97 ± 0.05 | 5.95 ± 1.45 | 5.67 ± 1.13 | 1.66 ± 0.11 | 1.04 ± 0.07 | 1.58 ± 0.05 | -74.2 ± 208.5 |
| x_rough_flat_all | 66 | 5/5 (100%) | 0 | 105.8 ± 7.0 | 160 ± 11 | -69.7 ± 33.3 | 2.2 ± 6.4 | 95.9 ± 4.3 | -269.5 ± 23.3 | 3.51 ± 0.05 | 3.03 ± 0.04 | 5.84 ± 1.22 | 5.37 ± 0.99 | 1.60 ± 0.14 | 1.01 ± 0.08 | 1.41 ± 0.05 | 236.7 ± 427.5 |
| x_flat_up20_none | 66 | 0/5 (0%) | 0 | 17.8 ± 3.7 | 27 ± 6 | -71.2 ± 61.1 | -8.6 ± 2.2 | 81.4 ± 12.3 | -294.6 ± 33.8 | 3.55 ± 0.11 | 2.92 ± 0.05 | 18.85 ± 4.51 | 17.86 ± 4.21 | 13.82 ± 2.90 | 3.44 ± 0.69 | 6.95 ± 0.17 | 20.3 ± 146.1 |
| x_down20_flat_after | 66 | 5/5 (100%) | 0 | 82.4 ± 4.5 | 124 ± 7 | -9.5 ± 4.8 | 8.9 ± 5.0 | 118.2 ± 2.9 | -303.2 ± 17.2 | 4.43 ± 0.04 | 3.09 ± 0.05 | 6.69 ± 0.75 | 7.25 ± 0.55 | 1.38 ± 0.12 | 1.34 ± 0.22 | 13.56 ± 0.20 | -11.3 ± 40.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_at | 100% | 100% | 100% | 102% | 104% | 102% |
| x_rough_flat_before | 100% | 100% | 100% | 103% | 105% | 104% |
| x_rough_flat_all | 100% | 100% | 100% | 105% | 105% | 103% |
| x_flat_up20_none | 100% | 194% | 124% | 103% | 354% | 105% |
| x_down20_flat_after | 61% | 100% | 100% | 102% | 116% | 105% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_at | 46% | 100% | 82% | 7.8% | 2.2% |
| x_rough_flat_before | 54% | 100% | 97% | 9.3% | 4.9% |
| x_rough_flat_all | 51% | 100% | 99% | 8.0% | 6.0% |
| x_flat_up20_none | 47% | 100% | 100% | 7.4% | 10.8% |
| x_down20_flat_after | 46% | 90% | 83% | 2.4% | 1.9% |
