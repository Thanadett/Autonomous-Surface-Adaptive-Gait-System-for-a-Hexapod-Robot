# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 06:23:20; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_before | 66 | 5/5 (100%) | 0 | 63.9 ± 1.1 | 96 ± 2 | -35.1 ± 41.1 | -7.4 ± 0.9 | 67.6 ± 4.5 | -287.5 ± 25.7 | 3.56 ± 0.05 | 2.87 ± 0.02 | 4.13 ± 0.56 | 4.34 ± 0.67 | 1.32 ± 0.04 | 0.95 ± 0.08 | 1.68 ± 0.10 | 19.6 ± 43.4 |
| x_flat_rough_all | 66 | 5/5 (100%) | 0 | 63.5 ± 0.8 | 96 ± 1 | -49.2 ± 44.0 | -5.9 ± 1.3 | 73.9 ± 3.6 | -235.7 ± 70.9 | 3.65 ± 0.04 | 2.99 ± 0.05 | 3.08 ± 0.40 | 3.51 ± 0.48 | 1.29 ± 0.03 | 0.86 ± 0.02 | 1.52 ± 0.07 | 26.6 ± 36.6 |
| x_rough_flat_none | 66 | 5/5 (100%) | 0 | 60.5 ± 1.2 | 91 ± 2 | -55.5 ± 50.8 | -6.4 ± 1.3 | 73.7 ± 3.6 | -257.2 ± 80.7 | 3.65 ± 0.04 | 3.01 ± 0.04 | 3.79 ± 0.61 | 4.31 ± 0.57 | 1.49 ± 0.09 | 1.03 ± 0.05 | 1.83 ± 0.13 | 12.5 ± 92.5 |
| x_flat_up20_after | 66 | 5/5 (100%) | 0 | 53.7 ± 5.9 | 81 ± 9 | -69.1 ± 101.4 | -4.0 ± 3.6 | 84.5 ± 3.6 | -301.2 ± 7.5 | 3.59 ± 0.04 | 3.09 ± 0.07 | 9.90 ± 1.56 | 9.59 ± 1.55 | 2.41 ± 0.46 | 2.38 ± 0.35 | 13.64 ± 0.47 | -16.7 ± 126.2 |
| x_down20_flat_at | 66 | 5/5 (100%) | 0 | 88.4 ± 0.9 | 133 ± 1 | -9.2 ± 0.8 | 63.3 ± 23.4 | 122.4 ± 1.4 | -244.2 ± 124.1 | 4.49 ± 0.03 | 3.11 ± 0.04 | 6.10 ± 1.27 | 6.70 ± 1.34 | 1.34 ± 0.03 | 1.18 ± 0.06 | 13.84 ± 0.09 | 0.5 ± 35.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_before | 92% | 123% | 100% | 102% | 104% | 102% |
| x_flat_rough_all | 83% | 100% | 100% | 102% | 105% | 104% |
| x_rough_flat_none | 100% | 95% | 100% | 102% | 105% | 105% |
| x_flat_up20_after | 100% | 184% | 119% | 103% | 395% | 104% |
| x_down20_flat_at | 61% | 96% | 100% | 102% | 104% | 101% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_before | 44% | 100% | 79% | 8.7% | 0.9% |
| x_flat_rough_all | 42% | 100% | 81% | 10.1% | 1.4% |
| x_rough_flat_none | 43% | 100% | 87% | 10.4% | 2.3% |
| x_flat_up20_after | 31% | 93% | 89% | 3.9% | 3.3% |
| x_down20_flat_at | 47% | 89% | 83% | 2.2% | 2.1% |
