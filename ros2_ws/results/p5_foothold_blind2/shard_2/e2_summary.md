# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 12:42:50; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 104 | 6/6 (100%) | 0 | 102.2 ± 0.4 | 98 ± 0 | -3.6 ± 0.3 | 3.8 ± 3.2 | 95.3 ± 1.3 | -243.2 ± 7.7 | 3.39 ± 0.02 | 3.00 ± 0.05 | 3.86 ± 0.66 | 3.12 ± 0.70 | 1.17 ± 0.02 | 0.67 ± 0.04 | 0.70 ± 0.06 | -1.2 ± 13.1 |
| tripod_rough40_s35 | 104 | 4/6 (67%) | 0 | 60.2 ± 32.3 | 58 ± 31 | -123.5 ± 73.6 | -15.3 ± 28.3 | 80.1 ± 11.7 | -227.6 ± 56.1 | 3.40 ± 0.20 | 3.01 ± 0.17 | 12.13 ± 8.01 | 11.53 ± 7.80 | 3.31 ± 2.31 | 1.92 ± 0.43 | 2.11 ± 0.37 | 200.8 ± 241.3 |
| ripple_obst10_s35 | 56 | 6/6 (100%) | 0 | 56.0 ± 0.2 | 101 ± 0 | -15.5 ± 1.6 | -5.8 ± 0.8 | 65.3 ± 3.2 | -247.0 ± 68.8 | 3.56 ± 0.04 | 2.90 ± 0.10 | 1.72 ± 0.33 | 2.56 ± 0.48 | 1.21 ± 0.02 | 0.72 ± 0.03 | 0.96 ± 0.07 | 2.1 ± 2.9 |
| ripple_rough40_s35 | 56 | 6/6 (100%) | 0 | 45.4 ± 2.1 | 82 ± 4 | -68.4 ± 79.7 | -11.6 ± 2.1 | 52.0 ± 4.9 | -207.7 ± 77.0 | 3.35 ± 0.08 | 2.86 ± 0.06 | 6.17 ± 0.66 | 6.56 ± 0.63 | 2.07 ± 0.22 | 1.88 ± 0.16 | 3.36 ± 0.13 | 60.6 ± 60.1 |
| wave_obst10_s35 | 22 | 6/6 (100%) | 0 | 22.1 ± 0.2 | 99 ± 1 | -18.0 ± 0.4 | -1.9 ± 0.8 | 81.8 ± 5.5 | -248.1 ± 111.9 | 3.99 ± 0.07 | 3.04 ± 0.06 | 1.10 ± 0.29 | 1.35 ± 0.29 | 1.37 ± 0.02 | 0.33 ± 0.02 | 1.06 ± 0.06 | 8.2 ± 14.2 |
| wave_rough40_s35 | 22 | 5/6 (83%) | 0 | 16.3 ± 3.6 | 73 ± 16 | -96.3 ± 44.6 | -4.5 ± 1.3 | 68.7 ± 9.0 | -242.8 ± 70.8 | 3.64 ± 0.21 | 2.96 ± 0.10 | 4.73 ± 2.68 | 4.78 ± 2.47 | 3.24 ± 1.36 | 1.65 ± 0.41 | 3.14 ± 1.01 | 117.0 ± 147.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 49% | 96% | 100% | 101% | 103% | 101% |
| tripod_rough40_s35 | 100% | 100% | 100% | 105% | 105% | 225% |
| ripple_obst10_s35 | 51% | 100% | 100% | 101% | 103% | 102% |
| ripple_rough40_s35 | 100% | 106% | 105% | 103% | 104% | 104% |
| wave_obst10_s35 | 54% | 100% | 100% | 101% | 104% | 102% |
| wave_rough40_s35 | 106% | 176% | 106% | 105% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 46% | 79% | 72% | 3.1% | 1.6% |
| tripod_rough40_s35 | 72% | 100% | 98% | 9.4% | 8.0% |
| ripple_obst10_s35 | 33% | 100% | 79% | 12.5% | 0.8% |
| ripple_rough40_s35 | 47% | 100% | 91% | 13.3% | 3.2% |
| wave_obst10_s35 | 27% | 100% | 84% | 12.5% | 0.8% |
| wave_rough40_s35 | 51% | 100% | 92% | 14.6% | 4.5% |
