# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-19 21:09:13; seed 2; course 0.5 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 141 | 3/3 (100%) | 0 | 144.5 ± 0.2 | 102 ± 0 | 73.6 ± 1.2 | 76.8 ± 1.5 | 114.1 ± 1.0 | -165.9 ± 201.0 | 3.65 ± 0.02 | 3.02 ± 0.07 | 3.54 ± 0.45 | 2.58 ± 0.06 | 1.04 ± 0.00 | 0.18 ± 0.06 | 0.35 ± 0.16 | 0.2 ± 0.8 |
| tripod_r20_mu080_s20 | 141 | 3/3 (100%) | 0 | 141.9 ± 0.7 | 101 ± 1 | 47.4 ± 0.5 | 50.2 ± 0.5 | 96.1 ± 0.6 | -225.6 ± 56.1 | 3.63 ± 0.01 | 2.99 ± 0.07 | 3.89 ± 0.56 | 1.69 ± 0.39 | 0.94 ± 0.02 | 0.42 ± 0.09 | 16.66 ± 0.03 | 1.1 ± 1.2 |
| tripod_r35_mu080_s20 | 141 | 3/3 (100%) | 0 | 129.3 ± 2.4 | 92 ± 2 | 16.6 ± 0.3 | 19.8 ± 0.2 | 58.2 ± 0.7 | -106.4 ± 103.3 | 3.56 ± 0.05 | 3.00 ± 0.04 | 8.35 ± 0.98 | 5.50 ± 0.76 | 0.93 ± 0.03 | 0.64 ± 0.29 | 31.65 ± 0.03 | -0.9 ± 3.0 |
| ripple_flat_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.8 ± 0.2 | 105 ± 0 | 103.0 ± 0.6 | 105.7 ± 0.4 | 123.5 ± 0.5 | -287.1 ± 17.8 | 4.37 ± 0.00 | 3.57 ± 0.04 | 1.72 ± 0.11 | 2.53 ± 0.23 | 1.05 ± 0.01 | 0.50 ± 0.12 | 0.61 ± 0.21 | 0.5 ± 1.2 |
| ripple_r20_mu080_s20 | 79 | 3/3 (100%) | 0 | 82.7 ± 0.1 | 105 ± 0 | 74.0 ± 0.2 | 77.1 ± 0.1 | 113.6 ± 0.6 | -270.3 ± 19.1 | 4.38 ± 0.01 | 3.26 ± 0.07 | 1.68 ± 0.22 | 2.83 ± 0.11 | 0.87 ± 0.02 | 0.16 ± 0.16 | 16.64 ± 0.02 | 0.2 ± 0.6 |
| ripple_r35_mu080_s20 | 79 | 3/3 (100%) | 0 | 79.2 ± 0.8 | 101 ± 1 | 39.7 ± 0.3 | 42.9 ± 0.4 | 83.8 ± 0.6 | -182.6 ± 174.6 | 4.38 ± 0.01 | 3.19 ± 0.04 | 2.62 ± 0.45 | 2.47 ± 0.42 | 0.98 ± 0.01 | 1.11 ± 0.57 | 31.65 ± 0.03 | 1.3 ± 1.3 |
| wave_flat_mu080_s20 | 34 | 3/3 (100%) | 0 | 35.1 ± 0.0 | 105 ± 0 | 117.5 ± 0.1 | 120.1 ± 0.2 | 148.7 ± 0.1 | -292.2 ± 10.5 | 5.19 ± 0.00 | 4.15 ± 0.08 | 0.95 ± 0.14 | 1.03 ± 0.13 | 1.05 ± 0.02 | 0.34 ± 0.04 | 0.29 ± 0.03 | -0.3 ± 1.2 |
| wave_r20_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.9 ± 0.0 | 104 ± 0 | 87.9 ± 0.2 | 90.2 ± 0.1 | 138.2 ± 0.2 | -293.5 ± 12.8 | 5.19 ± 0.00 | 4.08 ± 0.05 | 0.83 ± 0.10 | 0.78 ± 0.06 | 0.88 ± 0.01 | 0.44 ± 0.08 | 16.65 ± 0.01 | 2.9 ± 1.8 |
| wave_r35_mu080_s20 | 34 | 3/3 (100%) | 0 | 34.1 ± 0.2 | 102 ± 0 | 51.9 ± 1.0 | 54.2 ± 0.2 | 101.5 ± 0.4 | -269.9 ± 35.4 | 5.19 ± 0.01 | 4.01 ± 0.07 | 1.00 ± 0.10 | 0.63 ± 0.09 | 0.99 ± 0.00 | 0.74 ± 1.08 | 31.65 ± 0.05 | 3.5 ± 0.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 66% | 83% | 100% | 81% | 100% | 99% |
| tripod_r20_mu080_s20 | 59% | 74% | 97% | 57% | 100% | 99% |
| tripod_r35_mu080_s20 | 68% | 97% | 100% | 78% | 100% | 84% |
| ripple_flat_mu080_s20 | 80% | 77% | 100% | 70% | 101% | 99% |
| ripple_r20_mu080_s20 | 64% | 83% | 100% | 79% | 99% | 100% |
| ripple_r35_mu080_s20 | 72% | 88% | 100% | 54% | 100% | 96% |
| wave_flat_mu080_s20 | 70% | 88% | 100% | 73% | 100% | 100% |
| wave_r20_mu080_s20 | 71% | 87% | 100% | 62% | 100% | 100% |
| wave_r35_mu080_s20 | 63% | 97% | 100% | 56% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_mu080_s20 | 46% | 72% | 62% | 0.4% | 0.1% |
| tripod_r20_mu080_s20 | 24% | 70% | 77% | 0.1% | 0.2% |
| tripod_r35_mu080_s20 | 33% | 74% | 63% | 0.1% | 0.0% |
| ripple_flat_mu080_s20 | 32% | 100% | 89% | 9.6% | 1.3% |
| ripple_r20_mu080_s20 | 21% | 80% | 76% | 0.0% | 0.1% |
| ripple_r35_mu080_s20 | 34% | 52% | 55% | 0.1% | 0.0% |
| wave_flat_mu080_s20 | 32% | 99% | 91% | 6.4% | 2.8% |
| wave_r20_mu080_s20 | 24% | 85% | 78% | 0.5% | 0.1% |
| wave_r35_mu080_s20 | 39% | 63% | 61% | 0.0% | 0.0% |
