# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-16 15:18:53; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) | Cadence k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_nominal_h010 | 25 | 0/2 (0%) | 0 | 6.4 ± 0.0 | 26 ± 0 | -5.5 ± 0.0 | -2.9 ± 0.0 | 29.2 ± 0.2 | -105.1 ± 0.0 | 2.95 ± 0.03 | 2.46 ± 0.00 | 3.02 ± 0.01 | 3.14 ± 0.05 | 9.26 ± 0.04 | 0.70 ± 0.00 | 1.20 ± 0.04 | -3.3 ± 2.8 | 1.00 ± 0.00 |
| tripod_high_h010 | 25 | 3/3 (100%) | 0 | 22.8 ± 0.0 | 91 ± 0 | -6.1 ± 0.3 | -2.6 ± 0.1 | 99.9 ± 0.7 | -107.2 ± 0.5 | 3.42 ± 0.02 | 3.06 ± 0.01 | 0.86 ± 0.01 | 0.80 ± 0.01 | 2.32 ± 0.01 | 0.75 ± 0.00 | 1.12 ± 0.01 | -0.2 ± 1.0 | 1.19 ± 0.00 |
| tripod_high_h020 | 25 | 0/2 (0%) | 0 | 8.9 ± 1.4 | 36 ± 6 | -100.6 ± 1.2 | -5.9 ± 0.2 | 36.2 ± 8.1 | -105.4 ± 2.1 | 2.90 ± 0.07 | 2.56 ± 0.09 | 1.87 ± 0.07 | 1.81 ± 0.03 | 9.16 ± 1.53 | 1.25 ± 0.02 | 2.62 ± 0.04 | -1.3 ± 4.4 | 1.19 ± 0.00 |
| ripple_nominal_h010 | 25 | 0/2 (0%) | 0 | 6.9 ± 0.1 | 28 ± 1 | -7.9 ± 0.4 | -3.9 ± 0.0 | 14.2 ± 1.0 | -102.6 ± 0.0 | 2.96 ± 0.00 | 2.38 ± 0.01 | 3.61 ± 0.06 | 3.78 ± 0.08 | 6.12 ± 0.14 | 0.59 ± 0.00 | 1.70 ± 0.03 | -7.7 ± 1.8 | 1.00 ± 0.00 |
| ripple_high_h010 | 25 | 3/3 (100%) | 0 | 23.2 ± 0.1 | 93 ± 0 | -8.0 ± 0.0 | -4.0 ± 0.1 | 53.3 ± 0.6 | -104.5 ± 0.2 | 3.29 ± 0.02 | 2.67 ± 0.01 | 1.09 ± 0.06 | 1.46 ± 0.04 | 1.51 ± 0.02 | 0.69 ± 0.01 | 1.29 ± 0.03 | -7.3 ± 3.6 | 1.23 ± 0.00 |
| ripple_high_h020 | 25 | 1/3 (33%) | 0 | 9.1 ± 3.2 | 37 ± 13 | -97.3 ± 0.5 | -7.3 ± 0.2 | 19.3 ± 7.2 | -109.0 ± 5.2 | 2.89 ± 0.07 | 2.43 ± 0.05 | 2.54 ± 0.16 | 2.60 ± 0.15 | 7.19 ± 2.79 | 1.06 ± 0.03 | 3.20 ± 0.10 | -8.1 ± 15.9 | 1.23 ± 0.00 |
| wave_nominal_h010 | 24 | 0/2 (0%) | 0 | 6.2 ± 0.1 | 25 ± 1 | -14.5 ± 0.1 | -9.8 ± 0.0 | 18.5 ± 0.8 | -96.5 ± 0.0 | 3.37 ± 0.01 | 2.56 ± 0.01 | 1.66 ± 0.06 | 1.75 ± 0.01 | 4.90 ± 0.30 | 0.43 ± 0.00 | 2.09 ± 0.00 | 13.3 ± 7.2 | 1.00 ± 0.00 |
| wave_high_h010 | 19 | 3/3 (100%) | 0 | 16.2 ± 0.2 | 86 ± 1 | -69.0 ± 46.0 | -6.5 ± 0.2 | 74.5 ± 0.4 | -99.6 ± 0.4 | 3.93 ± 0.03 | 2.84 ± 0.02 | 1.20 ± 0.13 | 1.46 ± 0.14 | 1.31 ± 0.02 | 0.40 ± 0.01 | 1.60 ± 0.02 | 1.1 ± 16.5 | 1.30 ± 0.00 |
| wave_high_h020 | 19 | 0/2 (0%) | 0 | 0.4 ± 0.1 | 2 ± 0 | 52.9 ± 69.7 | 113.6 ± 0.0 | 158.0 ± 0.3 | -5.2 ± 0.1 | 5.40 ± 0.01 | 4.41 ± 0.02 | 8.04 ± 0.25 | 7.64 ± 0.24 | 110.44 ± 14.57 | 0.02 ± 0.00 | 0.02 ± 0.00 | 1.9 ± 11.5 | 1.30 ± 0.00 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_nominal_h010 | 14% | 37% | 29% | 100% | 102% | 101% |
| tripod_high_h010 | 14% | 37% | 35% | 101% | 102% | 102% |
| tripod_high_h020 | 22% | 76% | 74% | 101% | 104% | 103% |
| ripple_nominal_h010 | 24% | 46% | 33% | 101% | 102% | 102% |
| ripple_high_h010 | 23% | 42% | 41% | 101% | 102% | 102% |
| ripple_high_h020 | 66% | 78% | 100% | 101% | 104% | 103% |
| wave_nominal_h010 | 49% | 53% | 57% | 100% | 102% | 101% |
| wave_high_h010 | 77% | 45% | 72% | 101% | 102% | 102% |
| wave_high_h020 | 92% | 35% | 98% | 102% | 102% | 101% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_nominal_h010 | 28% | 100% | 85% | 17.1% | 0.8% |
| tripod_high_h010 | 45% | 99% | 75% | 6.8% | 2.3% |
| tripod_high_h020 | 38% | 100% | 75% | 14.5% | 1.8% |
| ripple_nominal_h010 | 12% | 100% | 84% | 21.6% | 0.3% |
| ripple_high_h010 | 28% | 100% | 85% | 15.3% | 0.9% |
| ripple_high_h020 | 31% | 100% | 73% | 19.9% | 1.7% |
| wave_nominal_h010 | 12% | 100% | 85% | 21.4% | 0.5% |
| wave_high_h010 | 21% | 100% | 83% | 17.9% | 1.5% |
| wave_high_h020 | 100% | 100% | 100% | 11.0% | 8.1% |

## Obstacle ladder: successes / trials per height (pass = at least 2/3; a failing height stops early)

| Group | 10 mm | 20 mm | Highest passed |
|---|---:|---:|---:|
| tripod_nominal | 0/2 |  | 0 mm |
| tripod_high | 3/3 | 0/2 | 10 mm |
| ripple_nominal | 0/2 |  | 0 mm |
| ripple_high | 3/3 | 1/3 | 10 mm |
| wave_nominal | 0/2 |  | 0 mm |
| wave_high | 3/3 | 0/2 | 10 mm |
