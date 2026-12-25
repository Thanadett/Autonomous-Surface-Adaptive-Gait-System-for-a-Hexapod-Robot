# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:36:30; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_tripod_b100_s30_v100 | 127 | 3/3 (100%) | 0 | 130.6 ± 0.1 | 103 ± 0 | 72.0 ± 0.4 | 75.2 ± 0.2 | 108.0 ± 0.4 | -10.6 ± 133.4 | 3.49 ± 0.01 | 3.09 ± 0.01 | 4.66 ± 0.08 | 3.36 ± 0.33 | 1.06 ± 0.00 | 0.12 ± 0.04 | 0.22 ± 0.08 | 1.5 ± 4.0 |
| p_ramp20_mu0.8_tripod_b100_s30_v100 | 127 | 3/3 (100%) | 0 | 128.6 ± 0.5 | 101 ± 0 | 43.4 ± 0.7 | 46.6 ± 0.1 | 88.3 ± 0.7 | -115.1 ± 137.6 | 3.46 ± 0.02 | 3.10 ± 0.01 | 4.87 ± 0.37 | 1.79 ± 0.23 | 0.95 ± 0.01 | 0.42 ± 0.17 | 18.32 ± 0.01 | -0.9 ± 4.5 |
| p_rampdn20_mu0.8_tripod_b100_s30_v100 | 127 | 3/3 (100%) | 0 | 136.7 ± 0.1 | 107 ± 0 | 79.2 ± 0.7 | 86.2 ± 1.2 | 143.4 ± 1.6 | -63.1 ± 170.4 | 5.18 ± 0.07 | 3.08 ± 0.03 | 4.78 ± 0.37 | 5.63 ± 0.72 | 1.06 ± 0.00 | 0.55 ± 0.14 | 18.32 ± 0.00 | 2.5 ± 5.0 |
| p_rough10-30_s301_tripod_b100_s30_v100 | 127 | 3/3 (100%) | 0 | 105.9 ± 5.9 | 83 ± 5 | -83.4 ± 2.1 | -1.1 ± 1.4 | 83.7 ± 3.3 | -159.7 ± 123.3 | 3.32 ± 0.02 | 2.98 ± 0.03 | 7.76 ± 1.89 | 6.78 ± 1.10 | 1.52 ± 0.02 | 1.09 ± 0.08 | 1.30 ± 0.08 | 32.8 ± 198.7 |
| p_rough10-30_s302_tripod_b100_s30_v100 | 127 | 3/3 (100%) | 0 | 108.9 ± 3.1 | 86 ± 2 | -60.0 ± 45.3 | -1.4 ± 1.2 | 90.1 ± 3.0 | -141.0 ± 41.1 | 3.43 ± 0.06 | 3.04 ± 0.04 | 6.64 ± 0.34 | 6.15 ± 0.41 | 1.62 ± 0.09 | 1.13 ± 0.04 | 1.37 ± 0.18 | -92.0 ± 67.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_tripod_b100_s30_v100 | 58% | 93% | 100% | 101% | 101% | 99% |
| p_ramp20_mu0.8_tripod_b100_s30_v100 | 56% | 83% | 88% | 56% | 100% | 99% |
| p_rampdn20_mu0.8_tripod_b100_s30_v100 | 59% | 72% | 85% | 101% | 101% | 83% |
| p_rough10-30_s301_tripod_b100_s30_v100 | 100% | 96% | 100% | 102% | 105% | 102% |
| p_rough10-30_s302_tripod_b100_s30_v100 | 87% | 250% | 179% | 102% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_patch_mu0.8_tripod_b100_s30_v100 | 46% | 72% | 61% | 0.1% | 0.0% |
| p_ramp20_mu0.8_tripod_b100_s30_v100 | 22% | 69% | 75% | 0.1% | 0.1% |
| p_rampdn20_mu0.8_tripod_b100_s30_v100 | 56% | 78% | 63% | 0.1% | 0.0% |
| p_rough10-30_s301_tripod_b100_s30_v100 | 53% | 100% | 94% | 7.1% | 3.5% |
| p_rough10-30_s302_tripod_b100_s30_v100 | 55% | 100% | 97% | 7.6% | 5.3% |
