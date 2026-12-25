# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 12:43:09; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 104 | 6/6 (100%) | 0 | 90.1 ± 0.6 | 87 ± 1 | -21.7 ± 32.2 | -1.0 ± 0.7 | 87.6 ± 2.4 | -242.3 ± 114.1 | 3.40 ± 0.02 | 2.97 ± 0.06 | 5.86 ± 1.32 | 5.54 ± 1.30 | 1.56 ± 0.06 | 1.21 ± 0.02 | 1.81 ± 0.06 | 7.2 ± 44.4 |
| tripod_top25_s35 | 104 | 0/6 (0%) | 0 | 5.8 ± 1.0 | 6 ± 1 | -16.9 ± 0.5 | -12.7 ± 1.6 | 74.2 ± 5.8 | -268.5 ± 53.0 | 3.45 ± 0.08 | 2.85 ± 0.05 | 19.49 ± 2.38 | 17.90 ± 2.23 | 26.67 ± 4.06 | 3.27 ± 0.11 | 8.00 ± 0.27 | -29.5 ± 96.9 |
| ripple_obst20_s35 | 56 | 6/6 (100%) | 0 | 51.1 ± 1.4 | 92 ± 2 | -34.2 ± 35.6 | -10.6 ± 0.2 | 55.0 ± 3.4 | -257.2 ± 29.3 | 3.40 ± 0.04 | 2.82 ± 0.06 | 3.24 ± 0.31 | 4.00 ± 0.33 | 1.53 ± 0.04 | 1.34 ± 0.05 | 2.24 ± 0.07 | -8.4 ± 27.8 |
| ripple_top25_s35 | 56 | 0/6 (0%) | 0 | 22.2 ± 0.7 | 40 ± 1 | -42.5 ± 29.5 | 7.0 ± 1.0 | 41.9 ± 1.4 | -274.4 ± 15.5 | 3.20 ± 0.02 | 2.95 ± 0.04 | 15.22 ± 3.25 | 14.75 ± 3.15 | 4.37 ± 0.23 | 2.98 ± 0.03 | 20.39 ± 0.05 | 16.5 ± 13.7 |
| wave_obst20_s35 | 22 | 6/6 (100%) | 0 | 20.6 ± 0.4 | 92 ± 2 | -59.6 ± 58.2 | -4.9 ± 2.0 | 71.7 ± 1.8 | -259.3 ± 81.9 | 3.80 ± 0.02 | 3.02 ± 0.05 | 1.74 ± 0.39 | 2.03 ± 0.42 | 1.78 ± 0.08 | 0.71 ± 0.03 | 2.48 ± 0.12 | 5.4 ± 17.1 |
| wave_top25_s35 | 22 | 0/6 (0%) | 0 | 4.4 ± 2.5 | 19 ± 11 | -41.9 ± 41.8 | -1.9 ± 4.0 | 51.7 ± 6.4 | -265.6 ± 120.2 | 3.47 ± 0.14 | 2.89 ± 0.09 | 9.11 ± 2.94 | 8.62 ± 2.62 | 19.72 ± 7.62 | 2.58 ± 0.26 | 10.55 ± 4.12 | 5.8 ± 127.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 100% | 92% | 100% | 101% | 104% | 102% |
| tripod_top25_s35 | 100% | 142% | 107% | 103% | 243% | 105% |
| ripple_obst20_s35 | 57% | 101% | 100% | 102% | 104% | 103% |
| ripple_top25_s35 | 67% | 100% | 100% | 103% | 105% | 102% |
| wave_obst20_s35 | 59% | 100% | 100% | 102% | 105% | 102% |
| wave_top25_s35 | 66% | 119% | 100% | 102% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 52% | 100% | 96% | 6.2% | 4.3% |
| tripod_top25_s35 | 38% | 101% | 100% | 6.9% | 7.7% |
| ripple_obst20_s35 | 36% | 100% | 80% | 12.2% | 1.0% |
| ripple_top25_s35 | 38% | 94% | 90% | 4.4% | 2.3% |
| wave_obst20_s35 | 28% | 100% | 85% | 13.1% | 0.7% |
| wave_top25_s35 | 34% | 100% | 98% | 12.6% | 9.2% |
