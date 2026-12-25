# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 11:53:39; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 104 | 6/6 (100%) | 0 | 103.1 ± 0.5 | 99 ± 0 | -3.2 ± 0.7 | 30.1 ± 31.5 | 98.0 ± 2.5 | -255.8 ± 52.0 | 3.40 ± 0.04 | 3.04 ± 0.07 | 4.18 ± 0.44 | 3.34 ± 0.28 | 1.17 ± 0.02 | 0.67 ± 0.03 | 0.68 ± 0.03 | -2.6 ± 10.7 |
| tripod_rough40_s35 | 104 | 5/6 (83%) | 0 | 76.9 ± 28.1 | 74 ± 27 | -156.2 ± 86.9 | -13.9 ± 24.0 | 80.9 ± 6.2 | -262.5 ± 21.0 | 3.42 ± 0.15 | 2.99 ± 0.12 | 7.22 ± 4.33 | 6.69 ± 4.22 | 3.28 ± 3.73 | 1.36 ± 0.50 | 2.16 ± 0.31 | 8.1 ± 75.9 |
| ripple_obst10_s35 | 56 | 6/6 (100%) | 0 | 56.2 ± 0.3 | 101 ± 0 | -14.1 ± 2.3 | -0.1 ± 0.9 | 79.4 ± 4.1 | -279.6 ± 24.3 | 3.62 ± 0.06 | 2.76 ± 0.04 | 1.34 ± 0.14 | 1.55 ± 0.24 | 1.25 ± 0.04 | 0.79 ± 0.10 | 1.18 ± 0.15 | 6.5 ± 8.8 |
| ripple_rough40_s35 | 56 | 6/6 (100%) | 0 | 51.4 ± 3.3 | 92 ± 6 | -83.4 ± 106.2 | -7.7 ± 7.1 | 65.6 ± 10.7 | -238.8 ± 59.9 | 3.54 ± 0.10 | 2.81 ± 0.10 | 3.53 ± 0.49 | 3.77 ± 0.49 | 1.63 ± 0.12 | 1.87 ± 0.56 | 2.66 ± 0.82 | 62.7 ± 121.3 |
| wave_obst10_s35 | 22 | 6/6 (100%) | 0 | 22.6 ± 0.1 | 101 ± 1 | -8.1 ± 4.5 | 2.1 ± 2.4 | 100.6 ± 9.7 | -289.6 ± 11.8 | 4.19 ± 0.15 | 3.04 ± 0.10 | 0.92 ± 0.14 | 1.11 ± 0.14 | 1.67 ± 0.09 | 0.37 ± 0.04 | 1.04 ± 0.05 | 7.1 ± 6.8 |
| wave_rough40_s35 | 22 | 6/6 (100%) | 0 | 20.6 ± 0.6 | 92 ± 3 | -44.7 ± 58.0 | -1.2 ± 2.6 | 83.3 ± 6.3 | -235.8 ± 78.8 | 4.01 ± 0.12 | 3.06 ± 0.08 | 2.41 ± 0.34 | 2.43 ± 0.25 | 2.23 ± 0.12 | 1.53 ± 0.29 | 3.50 ± 0.44 | 14.3 ± 28.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 54% | 96% | 100% | 101% | 102% | 102% |
| tripod_rough40_s35 | 100% | 133% | 100% | 105% | 105% | 103% |
| ripple_obst10_s35 | 50% | 105% | 100% | 101% | 104% | 103% |
| ripple_rough40_s35 | 100% | 100% | 100% | 102% | 105% | 104% |
| wave_obst10_s35 | 55% | 100% | 100% | 101% | 103% | 102% |
| wave_rough40_s35 | 97% | 100% | 100% | 102% | 103% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_obst10_s35 | 46% | 75% | 70% | 2.6% | 1.5% |
| tripod_rough40_s35 | 61% | 98% | 97% | 7.3% | 6.4% |
| ripple_obst10_s35 | 40% | 100% | 76% | 9.4% | 0.7% |
| ripple_rough40_s35 | 44% | 100% | 81% | 9.4% | 1.5% |
| wave_obst10_s35 | 30% | 100% | 92% | 13.8% | 3.7% |
| wave_rough40_s35 | 47% | 100% | 96% | 13.1% | 5.1% |
