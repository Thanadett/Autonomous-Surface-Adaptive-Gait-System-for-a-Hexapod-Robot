# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 05:50:39; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_after | 66 | 5/5 (100%) | 0 | 71.9 ± 5.6 | 108 ± 8 | -48.6 ± 41.0 | -6.8 ± 0.9 | 71.4 ± 2.5 | -260.3 ± 36.7 | 3.43 ± 0.07 | 2.91 ± 0.05 | 5.81 ± 1.81 | 5.68 ± 1.92 | 1.60 ± 0.29 | 0.93 ± 0.06 | 1.55 ± 0.12 | 18.7 ± 260.6 |
| x_rough_flat_at | 66 | 5/5 (100%) | 0 | 79.9 ± 1.5 | 120 ± 2 | -76.9 ± 33.4 | -4.2 ± 1.0 | 76.0 ± 3.1 | -249.8 ± 58.2 | 3.53 ± 0.05 | 2.92 ± 0.07 | 4.75 ± 0.72 | 4.84 ± 0.71 | 1.58 ± 0.10 | 1.04 ± 0.07 | 1.77 ± 0.08 | -69.7 ± 86.4 |
| x_flat_up20_before | 66 | 5/5 (100%) | 0 | 68.3 ± 0.3 | 103 ± 1 | -34.5 ± 24.3 | 1.1 ± 0.6 | 76.4 ± 1.6 | -299.9 ± 9.0 | 3.65 ± 0.01 | 3.14 ± 0.07 | 6.21 ± 1.27 | 6.51 ± 1.28 | 1.22 ± 0.02 | 1.47 ± 0.07 | 14.70 ± 0.07 | 1.0 ± 8.0 |
| x_flat_up20_all | 66 | 5/5 (100%) | 0 | 64.2 ± 0.2 | 97 ± 0 | -17.9 ± 7.7 | 2.5 ± 0.7 | 82.5 ± 0.7 | -295.4 ± 18.4 | 3.78 ± 0.01 | 3.25 ± 0.04 | 5.51 ± 0.65 | 6.18 ± 0.74 | 1.18 ± 0.01 | 1.45 ± 0.09 | 14.22 ± 0.04 | 2.3 ± 14.0 |
| x_down20_flat_none | 66 | 5/5 (100%) | 0 | 66.9 ± 0.1 | 101 ± 0 | -8.7 ± 4.4 | 7.5 ± 1.6 | 115.8 ± 2.8 | -238.4 ± 122.1 | 4.55 ± 0.03 | 3.25 ± 0.03 | 4.37 ± 1.06 | 5.45 ± 1.25 | 1.27 ± 0.02 | 1.38 ± 0.09 | 12.09 ± 0.04 | 2.2 ± 9.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_after | 118% | 135% | 100% | 105% | 259% | 104% |
| x_rough_flat_at | 100% | 179% | 137% | 102% | 208% | 105% |
| x_flat_up20_before | 96% | 100% | 100% | 101% | 105% | 102% |
| x_flat_up20_all | 89% | 97% | 100% | 101% | 105% | 101% |
| x_down20_flat_none | 80% | 100% | 100% | 101% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_after | 48% | 100% | 86% | 7.9% | 3.2% |
| x_rough_flat_at | 50% | 100% | 91% | 9.4% | 4.0% |
| x_flat_up20_before | 29% | 88% | 81% | 1.4% | 1.8% |
| x_flat_up20_all | 25% | 92% | 83% | 3.0% | 1.5% |
| x_down20_flat_none | 38% | 100% | 85% | 6.2% | 1.1% |
