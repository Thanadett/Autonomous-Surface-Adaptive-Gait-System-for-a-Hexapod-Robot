# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:36:47; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 68 | 3/3 (100%) | 0 | 71.0 ± 0.0 | 105 ± 0 | 101.8 ± 0.1 | 105.0 ± 0.1 | 122.1 ± 0.3 | -164.0 ± 135.8 | 4.31 ± 0.01 | 3.67 ± 0.02 | 1.76 ± 0.05 | 2.73 ± 0.09 | 1.06 ± 0.00 | 0.44 ± 0.11 | 0.50 ± 0.08 | 2.8 ± 0.8 |
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 68 | 3/3 (100%) | 0 | 71.0 ± 0.0 | 105 ± 0 | 70.3 ± 0.3 | 73.3 ± 0.3 | 110.5 ± 0.5 | -72.8 ± 134.0 | 4.30 ± 0.00 | 3.42 ± 0.02 | 1.99 ± 0.21 | 3.31 ± 0.40 | 0.93 ± 0.01 | 0.41 ± 0.30 | 18.33 ± 0.01 | 0.1 ± 1.0 |
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 68 | 3/3 (100%) | 0 | 72.4 ± 0.0 | 107 ± 0 | 82.4 ± 0.2 | 85.1 ± 0.4 | 134.5 ± 0.7 | -100.3 ± 186.6 | 5.15 ± 0.02 | 3.35 ± 0.03 | 2.22 ± 0.15 | 4.64 ± 0.32 | 1.12 ± 0.01 | 0.56 ± 0.14 | 18.33 ± 0.01 | 0.6 ± 2.8 |
| p_rough10-30_s301_ripple_b100_s30_v100 | 68 | 3/3 (100%) | 0 | 64.2 ± 0.3 | 95 ± 0 | -18.1 ± 0.8 | -9.4 ± 1.0 | 56.7 ± 10.7 | -120.0 ± 0.6 | 3.41 ± 0.12 | 2.77 ± 0.06 | 3.40 ± 0.25 | 4.02 ± 0.48 | 1.33 ± 0.04 | 1.01 ± 0.04 | 1.73 ± 0.11 | -55.9 ± 42.7 |
| p_rough10-30_s302_ripple_b100_s30_v100 | 68 | 3/3 (100%) | 0 | 60.4 ± 2.4 | 89 ± 4 | -17.3 ± 1.0 | -9.5 ± 0.7 | 55.1 ± 3.5 | -114.2 ± 5.8 | 3.35 ± 0.06 | 2.83 ± 0.04 | 4.09 ± 0.04 | 4.54 ± 0.19 | 1.48 ± 0.09 | 1.07 ± 0.20 | 1.78 ± 0.22 | -72.9 ± 77.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 67% | 94% | 100% | 99% | 100% | 101% |
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 51% | 100% | 100% | 61% | 100% | 99% |
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 55% | 75% | 85% | 101% | 100% | 100% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 53% | 101% | 100% | 102% | 105% | 102% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 99% | 83% | 100% | 102% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 37% | 100% | 88% | 8.9% | 1.0% |
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 22% | 82% | 78% | 0.0% | 0.0% |
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 50% | 88% | 83% | 0.3% | 0.0% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 40% | 100% | 79% | 11.7% | 0.9% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 43% | 100% | 82% | 10.7% | 1.7% |
