# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 05:50:56; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| x_flat_rough_none | 66 | 5/5 (100%) | 0 | 110.7 ± 7.6 | 167 ± 11 | -25.6 ± 37.0 | 0.5 ± 2.4 | 90.3 ± 5.1 | -238.4 ± 82.3 | 3.39 ± 0.06 | 2.97 ± 0.06 | 6.57 ± 1.38 | 5.69 ± 1.17 | 1.46 ± 0.18 | 0.92 ± 0.06 | 1.31 ± 0.09 | 5.9 ± 244.8 |
| x_rough_flat_after | 66 | 5/5 (100%) | 0 | 73.0 ± 1.5 | 110 ± 2 | -61.5 ± 36.7 | -6.3 ± 1.9 | 70.7 ± 2.9 | -280.5 ± 23.1 | 3.43 ± 0.06 | 2.84 ± 0.08 | 4.79 ± 0.45 | 4.88 ± 0.44 | 1.70 ± 0.09 | 1.02 ± 0.06 | 1.92 ± 0.06 | 33.0 ± 117.7 |
| x_flat_up20_at | 66 | 5/5 (100%) | 0 | 67.9 ± 1.2 | 102 ± 2 | -50.5 ± 62.9 | 0.0 ± 0.6 | 76.5 ± 2.0 | -280.4 ± 15.5 | 3.58 ± 0.01 | 3.11 ± 0.04 | 6.27 ± 0.43 | 6.33 ± 0.46 | 1.32 ± 0.06 | 2.16 ± 0.83 | 14.67 ± 0.12 | -81.3 ± 128.5 |
| x_down20_flat_before | 66 | 5/5 (100%) | 0 | 98.8 ± 0.9 | 149 ± 1 | -7.0 ± 1.5 | 74.4 ± 2.2 | 121.8 ± 2.9 | -272.6 ± 29.3 | 4.43 ± 0.01 | 3.08 ± 0.02 | 6.92 ± 0.92 | 7.27 ± 0.90 | 1.28 ± 0.04 | 1.25 ± 0.08 | 13.31 ± 0.16 | -49.7 ± 38.7 |
| x_down20_flat_all | 66 | 5/5 (100%) | 0 | 121.1 ± 1.6 | 183 ± 2 | -8.3 ± 1.4 | 74.2 ± 1.6 | 122.2 ± 2.7 | -291.6 ± 19.5 | 4.29 ± 0.04 | 2.94 ± 0.04 | 6.70 ± 0.74 | 6.80 ± 0.79 | 1.30 ± 0.04 | 1.35 ± 0.07 | 11.78 ± 0.07 | -17.0 ± 39.3 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| x_flat_rough_none | 114% | 121% | 100% | 105% | 105% | 105% |
| x_rough_flat_after | 100% | 180% | 115% | 102% | 104% | 103% |
| x_flat_up20_at | 59% | 158% | 113% | 101% | 195% | 103% |
| x_down20_flat_before | 75% | 97% | 100% | 101% | 106% | 104% |
| x_down20_flat_all | 62% | 103% | 100% | 101% | 105% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| x_flat_rough_none | 53% | 98% | 93% | 5.4% | 4.0% |
| x_rough_flat_after | 52% | 100% | 93% | 10.5% | 3.7% |
| x_flat_up20_at | 29% | 88% | 80% | 2.0% | 1.4% |
| x_down20_flat_before | 49% | 88% | 81% | 2.0% | 1.3% |
| x_down20_flat_all | 53% | 80% | 70% | 2.5% | 1.6% |
