# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:37:04; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_wave_b100_s30_v100 | 27 | 3/3 (100%) | 0 | 28.6 ± 0.0 | 104 ± 0 | 117.2 ± 0.1 | 119.8 ± 0.1 | 147.0 ± 0.3 | -92.4 ± 160.8 | 5.15 ± 0.00 | 4.27 ± 0.03 | 0.99 ± 0.06 | 1.07 ± 0.07 | 1.10 ± 0.00 | 0.27 ± 0.01 | 0.25 ± 0.01 | 1.5 ± 3.0 |
| p_ramp20_mu0.8_wave_b100_s30_v100 | 27 | 3/3 (100%) | 0 | 28.4 ± 0.0 | 104 ± 0 | 85.2 ± 0.2 | 87.6 ± 0.0 | 135.6 ± 0.4 | -52.1 ± 96.7 | 5.15 ± 0.00 | 4.21 ± 0.02 | 0.98 ± 0.06 | 0.91 ± 0.04 | 0.93 ± 0.01 | 0.35 ± 0.22 | 18.33 ± 0.01 | 4.3 ± 0.9 |
| p_rampdn20_mu0.8_wave_b100_s30_v100 | 27 | 3/3 (100%) | 0 | 29.0 ± 0.0 | 106 ± 0 | 86.1 ± 0.4 | 88.9 ± 0.0 | 145.2 ± 0.2 | -88.2 ± 155.8 | 5.50 ± 0.00 | 4.15 ± 0.03 | 0.78 ± 0.03 | 1.03 ± 0.05 | 1.06 ± 0.00 | 0.60 ± 0.45 | 18.32 ± 0.01 | 3.4 ± 1.4 |
| p_rough10-30_s301_wave_b100_s30_v100 | 27 | 3/3 (100%) | 0 | 25.8 ± 0.2 | 94 ± 1 | -20.8 ± 0.6 | 0.4 ± 1.9 | 74.3 ± 9.4 | -99.3 ± 1.5 | 3.91 ± 0.08 | 2.96 ± 0.07 | 2.71 ± 0.07 | 2.83 ± 0.02 | 1.60 ± 0.05 | 0.66 ± 0.05 | 1.35 ± 0.09 | 37.0 ± 25.1 |
| p_rough10-30_s302_wave_b100_s30_v100 | 27 | 3/3 (100%) | 0 | 23.4 ± 0.7 | 85 ± 2 | -23.2 ± 0.4 | -2.9 ± 1.1 | 80.0 ± 9.3 | -197.9 ± 81.0 | 3.82 ± 0.06 | 2.98 ± 0.05 | 3.66 ± 0.57 | 3.66 ± 0.63 | 2.05 ± 0.27 | 0.74 ± 0.09 | 1.77 ± 0.10 | -176.8 ± 25.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_wave_b100_s30_v100 | 57% | 100% | 100% | 99% | 100% | 100% |
| p_ramp20_mu0.8_wave_b100_s30_v100 | 50% | 93% | 100% | 100% | 100% | 100% |
| p_rampdn20_mu0.8_wave_b100_s30_v100 | 55% | 92% | 87% | 100% | 100% | 100% |
| p_rough10-30_s301_wave_b100_s30_v100 | 38% | 73% | 92% | 101% | 103% | 102% |
| p_rough10-30_s302_wave_b100_s30_v100 | 100% | 89% | 100% | 102% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_patch_mu0.8_wave_b100_s30_v100 | 31% | 99% | 90% | 5.8% | 2.4% |
| p_ramp20_mu0.8_wave_b100_s30_v100 | 25% | 85% | 77% | 0.3% | 0.0% |
| p_rampdn20_mu0.8_wave_b100_s30_v100 | 50% | 86% | 77% | 0.1% | 0.0% |
| p_rough10-30_s301_wave_b100_s30_v100 | 35% | 100% | 87% | 12.8% | 2.3% |
| p_rough10-30_s302_wave_b100_s30_v100 | 48% | 100% | 87% | 12.7% | 2.5% |
