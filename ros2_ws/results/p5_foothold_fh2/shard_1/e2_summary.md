# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 11:53:18; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 104 | 6/6 (100%) | 0 | 105.3 ± 0.6 | 101 ± 1 | 41.5 ± 0.7 | 45.5 ± 0.3 | 87.3 ± 0.3 | -209.8 ± 124.2 | 3.44 ± 0.02 | 2.99 ± 0.09 | 3.90 ± 0.95 | 1.92 ± 0.51 | 0.96 ± 0.01 | 0.97 ± 0.87 | 19.14 ± 0.03 | -1.0 ± 8.1 |
| tripod_obst40_s35 | 104 | 1/6 (17%) | 0 | 20.7 ± 26.1 | 20 ± 25 | -183.1 ± 51.0 | -9.9 ± 10.4 | 72.7 ± 14.5 | -291.1 ± 15.8 | 3.58 ± 0.08 | 2.91 ± 0.13 | 17.87 ± 4.73 | 17.10 ± 4.46 | 47.86 ± 60.41 | 1.89 ± 0.91 | 3.15 ± 0.51 | -23.0 ± 158.0 |
| ripple_r20_s35 | 56 | 6/6 (100%) | 0 | 55.9 ± 0.1 | 101 ± 0 | 29.5 ± 0.3 | 33.7 ± 0.4 | 106.5 ± 0.6 | -287.1 ± 26.2 | 4.23 ± 0.01 | 3.05 ± 0.01 | 1.30 ± 0.06 | 1.19 ± 0.08 | 1.13 ± 0.02 | 0.48 ± 0.35 | 19.23 ± 0.01 | 1.5 ± 1.5 |
| ripple_obst40_s35 | 56 | 1/6 (17%) | 0 | 19.4 ± 6.2 | 35 ± 11 | -204.8 ± 72.4 | -29.8 ± 21.8 | 64.4 ± 5.9 | -290.8 ± 25.2 | 3.74 ± 0.06 | 2.81 ± 0.06 | 10.78 ± 0.59 | 10.62 ± 0.57 | 7.30 ± 2.55 | 2.43 ± 0.75 | 2.98 ± 0.31 | 207.1 ± 119.0 |
| wave_r20_s35 | 22 | 6/6 (100%) | 0 | 21.1 ± 1.2 | 94 ± 6 | 34.6 ± 27.7 | 48.2 ± 29.4 | 93.2 ± 31.5 | -289.2 ± 25.1 | 4.30 ± 0.63 | 3.09 ± 0.05 | 1.61 ± 0.80 | 1.44 ± 0.72 | 1.64 ± 0.22 | 3.54 ± 1.87 | 21.46 ± 1.83 | 0.6 ± 60.1 |
| wave_obst40_s35 | 22 | 4/6 (67%) | 0 | 12.5 ± 8.2 | 56 ± 37 | -65.9 ± 42.0 | -0.9 ± 2.1 | 90.6 ± 8.5 | -292.2 ± 24.1 | 4.08 ± 0.12 | 3.00 ± 0.07 | 5.40 ± 3.40 | 5.29 ± 3.25 | 15.38 ± 21.40 | 1.06 ± 0.40 | 2.65 ± 0.82 | -10.0 ± 86.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 57% | 98% | 100% | 93% | 100% | 99% |
| tripod_obst40_s35 | 100% | 105% | 104% | 497% | 145% | 105% |
| ripple_r20_s35 | 49% | 100% | 100% | 100% | 102% | 100% |
| ripple_obst40_s35 | 100% | 102% | 101% | 105% | 105% | 105% |
| wave_r20_s35 | 46% | 100% | 100% | 102% | 103% | 102% |
| wave_obst40_s35 | 100% | 100% | 100% | 104% | 105% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_r20_s35 | 22% | 69% | 74% | 0.2% | 0.1% |
| tripod_obst40_s35 | 92% | 100% | 100% | 8.9% | 12.2% |
| ripple_r20_s35 | 24% | 87% | 80% | 1.5% | 0.1% |
| ripple_obst40_s35 | 97% | 100% | 100% | 10.7% | 8.9% |
| wave_r20_s35 | 30% | 96% | 87% | 4.4% | 1.8% |
| wave_obst40_s35 | 65% | 100% | 99% | 10.7% | 7.2% |
