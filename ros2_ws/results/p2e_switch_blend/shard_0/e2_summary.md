# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 05:50:05; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_before | 66 | 5/5 (100%) | 0 | 64.8 ± 5.2 | 98 ± 8 | -77.1 ± 54.0 | -8.6 ± 1.5 | 65.4 ± 4.7 | -255.0 ± 17.4 | 3.48 ± 0.05 | 2.86 ± 0.03 | 4.95 ± 1.46 | 4.91 ± 1.37 | 1.50 ± 0.37 | 0.98 ± 0.13 | 1.76 ± 0.08 | -15.7 ± 31.3 |
| x_flat_rough_all | 66 | 5/5 (100%) | 0 | 63.3 ± 0.6 | 96 ± 1 | -52.6 ± 47.9 | -7.5 ± 1.0 | 68.6 ± 4.3 | -241.9 ± 74.2 | 3.59 ± 0.05 | 2.96 ± 0.03 | 3.27 ± 0.26 | 3.77 ± 0.25 | 1.30 ± 0.06 | 0.93 ± 0.05 | 1.61 ± 0.18 | 43.7 ± 17.5 |
| x_rough_flat_none | 66 | 5/5 (100%) | 0 | 60.5 ± 1.8 | 91 ± 3 | -35.7 ± 36.9 | -6.3 ± 1.1 | 72.7 ± 4.0 | -245.2 ± 77.4 | 3.66 ± 0.05 | 3.01 ± 0.04 | 3.91 ± 0.46 | 4.56 ± 0.58 | 1.48 ± 0.07 | 1.06 ± 0.06 | 1.85 ± 0.18 | 29.2 ± 73.2 |
| x_flat_up20_after | 66 | 5/5 (100%) | 0 | 52.0 ± 8.3 | 78 ± 12 | -33.6 ± 32.3 | -5.3 ± 2.7 | 83.2 ± 1.5 | -254.2 ± 90.4 | 3.59 ± 0.03 | 3.09 ± 0.02 | 10.14 ± 2.35 | 9.78 ± 2.34 | 2.70 ± 0.79 | 2.90 ± 0.29 | 13.47 ± 0.74 | -70.8 ± 194.6 |
| x_down20_flat_at | 66 | 5/5 (100%) | 0 | 85.5 ± 5.5 | 129 ± 8 | -33.7 ± 39.0 | 8.1 ± 7.2 | 118.2 ± 0.6 | -251.3 ± 128.1 | 4.43 ± 0.02 | 3.08 ± 0.04 | 7.53 ± 1.34 | 7.99 ± 1.52 | 1.53 ± 0.18 | 1.42 ± 0.27 | 13.44 ± 0.25 | 10.4 ± 101.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_before | 100% | 122% | 100% | 102% | 105% | 103% |
| x_flat_rough_all | 76% | 100% | 100% | 102% | 104% | 104% |
| x_rough_flat_none | 58% | 100% | 100% | 102% | 104% | 103% |
| x_flat_up20_after | 100% | 181% | 117% | 103% | 391% | 104% |
| x_down20_flat_at | 82% | 100% | 100% | 102% | 104% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_before | 44% | 100% | 84% | 9.0% | 2.2% |
| x_flat_rough_all | 41% | 100% | 82% | 10.1% | 1.5% |
| x_rough_flat_none | 44% | 100% | 88% | 10.8% | 2.4% |
| x_flat_up20_after | 32% | 92% | 91% | 3.6% | 3.9% |
| x_down20_flat_at | 48% | 88% | 86% | 2.2% | 3.0% |
