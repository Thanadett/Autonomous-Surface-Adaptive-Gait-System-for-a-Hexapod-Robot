# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:59:30; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 2.2, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 46 | 3/3 (100%) | 0 | 48.2 ± 0.0 | 105 ± 0 | 109.8 ± 0.2 | 112.8 ± 0.1 | 147.5 ± 0.1 | -174.6 ± 156.3 | 4.73 ± 0.00 | 3.93 ± 0.00 | 1.58 ± 0.09 | 2.00 ± 0.06 | 1.11 ± 0.01 | 0.43 ± 0.02 | 0.46 ± 0.03 | 2.3 ± 0.5 |
| p_rough10-30_s301_ripple_b100_s30_v100 | 46 | 3/3 (100%) | 0 | 43.6 ± 0.7 | 95 ± 2 | -74.0 ± 47.2 | -7.1 ± 2.4 | 54.7 ± 15.9 | -169.5 ± 106.1 | 3.54 ± 0.16 | 2.81 ± 0.02 | 2.83 ± 0.11 | 3.45 ± 0.29 | 1.44 ± 0.05 | 0.89 ± 0.07 | 1.71 ± 0.05 | -5.9 ± 21.6 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 53% | 100% | 100% | 76% | 100% | 100% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 100% | 85% | 94% | 101% | 105% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 29% | 99% | 95% | 5.5% | 3.9% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 27% | 100% | 82% | 14.7% | 1.5% |
