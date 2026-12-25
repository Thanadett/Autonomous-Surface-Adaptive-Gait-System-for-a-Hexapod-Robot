# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 11:53:52; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 104 | 6/6 (100%) | 0 | 96.5 ± 1.1 | 93 ± 1 | -10.3 ± 2.4 | -0.0 ± 1.3 | 93.1 ± 3.4 | -267.7 ± 30.9 | 3.48 ± 0.05 | 2.98 ± 0.06 | 4.21 ± 0.85 | 3.82 ± 0.81 | 1.46 ± 0.11 | 0.96 ± 0.04 | 1.22 ± 0.19 | 6.0 ± 29.4 |
| tripod_top25_s35 | 104 | 0/6 (0%) | 1 (height) | 30.6 ± 17.3 | 29 ± 17 | -93.6 ± 62.2 | -5.2 ± 2.9 | 67.3 ± 5.2 | -294.0 ± 37.4 | 3.44 ± 0.04 | 2.78 ± 0.12 | 11.88 ± 2.71 | 10.89 ± 2.69 | 8.22 ± 5.99 | 3.76 ± 1.45 | 12.19 ± 3.89 | 49.1 ± 117.8 |
| ripple_obst20_s35 | 56 | 6/6 (100%) | 0 | 53.5 ± 0.9 | 96 ± 2 | -29.8 ± 30.2 | -4.2 ± 2.9 | 71.2 ± 6.3 | -240.5 ± 107.0 | 3.56 ± 0.03 | 2.68 ± 0.10 | 1.71 ± 0.40 | 1.90 ± 0.46 | 1.39 ± 0.07 | 1.17 ± 0.24 | 1.74 ± 0.30 | -2.0 ± 14.2 |
| ripple_top25_s35 | 56 | 6/6 (100%) | 0 | 40.0 ± 3.7 | 72 ± 7 | -54.0 ± 23.2 | -1.4 ± 1.5 | 52.8 ± 2.5 | -288.0 ± 12.4 | 3.37 ± 0.06 | 2.84 ± 0.06 | 4.14 ± 0.97 | 3.86 ± 0.84 | 1.93 ± 0.30 | 2.04 ± 0.83 | 17.49 ± 1.11 | 32.5 ± 70.3 |
| wave_obst20_s35 | 22 | 6/6 (100%) | 0 | 21.4 ± 0.2 | 96 ± 1 | -19.6 ± 1.2 | 0.8 ± 1.4 | 94.2 ± 5.7 | -264.8 ± 71.6 | 4.17 ± 0.15 | 3.00 ± 0.09 | 1.21 ± 0.16 | 1.32 ± 0.17 | 1.88 ± 0.08 | 0.73 ± 0.07 | 1.72 ± 0.18 | 2.1 ± 15.9 |
| wave_top25_s35 | 22 | 4/6 (67%) | 0 | 11.8 ± 1.3 | 53 ± 6 | -61.7 ± 52.7 | -0.2 ± 1.6 | 72.5 ± 7.8 | -268.2 ± 79.5 | 3.96 ± 0.05 | 2.86 ± 0.03 | 3.79 ± 0.97 | 3.39 ± 0.85 | 3.55 ± 0.58 | 3.42 ± 1.61 | 15.26 ± 0.92 | 77.0 ± 135.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 100% | 100% | 100% | 102% | 104% | 103% |
| tripod_top25_s35 | 100% | 111% | 100% | 103% | 106% | 105% |
| ripple_obst20_s35 | 64% | 182% | 136% | 103% | 104% | 103% |
| ripple_top25_s35 | 100% | 108% | 100% | 103% | 106% | 104% |
| wave_obst20_s35 | 72% | 100% | 100% | 101% | 103% | 102% |
| wave_top25_s35 | 100% | 100% | 100% | 102% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_obst20_s35 | 48% | 98% | 92% | 6.0% | 4.1% |
| tripod_top25_s35 | 42% | 88% | 99% | 3.6% | 8.2% |
| ripple_obst20_s35 | 40% | 100% | 80% | 10.3% | 0.9% |
| ripple_top25_s35 | 34% | 86% | 90% | 2.2% | 3.6% |
| wave_obst20_s35 | 36% | 100% | 96% | 13.3% | 4.6% |
| wave_top25_s35 | 36% | 89% | 86% | 3.0% | 2.6% |
