# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 05:50:22; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_at | 66 | 5/5 (100%) | 0 | 66.4 ± 4.8 | 100 ± 7 | -20.7 ± 3.0 | -6.4 ± 3.4 | 73.0 ± 3.9 | -272.3 ± 30.7 | 3.50 ± 0.07 | 2.87 ± 0.05 | 5.58 ± 0.42 | 5.35 ± 0.35 | 1.60 ± 0.27 | 0.87 ± 0.09 | 1.55 ± 0.06 | -112.9 ± 199.8 |
| x_rough_flat_before | 66 | 5/5 (100%) | 0 | 81.8 ± 0.7 | 123 ± 1 | -45.4 ± 43.4 | -2.6 ± 1.5 | 81.9 ± 2.6 | -266.2 ± 33.1 | 3.56 ± 0.03 | 2.97 ± 0.02 | 6.27 ± 0.31 | 6.07 ± 0.22 | 1.56 ± 0.04 | 1.11 ± 0.05 | 1.65 ± 0.05 | -83.0 ± 101.7 |
| x_rough_flat_all | 66 | 5/5 (100%) | 0 | 105.5 ± 6.7 | 159 ± 10 | -53.9 ± 41.1 | -0.1 ± 3.1 | 92.0 ± 3.8 | -278.8 ± 25.2 | 3.47 ± 0.04 | 3.01 ± 0.04 | 6.88 ± 1.46 | 6.24 ± 1.26 | 1.65 ± 0.13 | 1.07 ± 0.07 | 1.49 ± 0.30 | -111.0 ± 323.9 |
| x_flat_up20_none | 66 | 0/5 (0%) | 0 | 18.7 ± 3.8 | 28 ± 6 | -87.4 ± 73.2 | -7.1 ± 3.1 | 85.6 ± 13.9 | -252.6 ± 90.8 | 3.57 ± 0.14 | 2.91 ± 0.06 | 17.27 ± 4.03 | 16.27 ± 3.86 | 12.74 ± 2.86 | 3.31 ± 0.35 | 6.91 ± 0.34 | 10.7 ± 131.2 |
| x_down20_flat_after | 66 | 5/5 (100%) | 0 | 87.1 ± 2.2 | 131 ± 3 | -6.1 ± 2.5 | 8.7 ± 3.4 | 112.7 ± 2.6 | -288.6 ± 37.3 | 4.38 ± 0.05 | 3.06 ± 0.06 | 7.43 ± 1.53 | 7.87 ± 1.54 | 1.38 ± 0.14 | 1.44 ± 0.08 | 13.66 ± 0.18 | 54.3 ± 75.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_at | 100% | 100% | 100% | 104% | 104% | 104% |
| x_rough_flat_before | 92% | 100% | 100% | 103% | 226% | 104% |
| x_rough_flat_all | 100% | 97% | 100% | 105% | 105% | 105% |
| x_flat_up20_none | 100% | 169% | 122% | 103% | 355% | 105% |
| x_down20_flat_after | 94% | 102% | 100% | 102% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_at | 47% | 100% | 89% | 8.5% | 3.6% |
| x_rough_flat_before | 51% | 100% | 96% | 9.2% | 4.5% |
| x_rough_flat_all | 58% | 100% | 99% | 7.9% | 5.7% |
| x_flat_up20_none | 46% | 99% | 100% | 6.4% | 11.7% |
| x_down20_flat_after | 47% | 87% | 83% | 2.0% | 1.7% |
