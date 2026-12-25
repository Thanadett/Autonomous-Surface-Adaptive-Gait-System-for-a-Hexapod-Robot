# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:55:20; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.43, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 91 | 3/3 (100%) | 0 | 94.6 ± 0.1 | 104 ± 0 | 88.0 ± 0.2 | 91.3 ± 0.1 | 117.2 ± 0.4 | -101.0 ± 170.5 | 3.88 ± 0.02 | 3.29 ± 0.02 | 3.19 ± 0.31 | 2.99 ± 0.24 | 1.11 ± 0.01 | 0.36 ± 0.08 | 0.26 ± 0.10 | -0.1 ± 1.1 |
| p_rough10-30_s301_ripple_b100_s30_v100 | 91 | 3/3 (100%) | 0 | 84.1 ± 1.1 | 93 ± 1 | -12.9 ± 0.8 | -7.2 ± 0.6 | 76.7 ± 4.9 | -96.4 ± 40.2 | 3.39 ± 0.03 | 2.91 ± 0.05 | 4.48 ± 0.40 | 4.45 ± 0.42 | 1.36 ± 0.08 | 1.00 ± 0.03 | 1.36 ± 0.02 | 27.9 ± 15.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 56% | 77% | 82% | 85% | 101% | 101% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 100% | 100% | 100% | 101% | 104% | 103% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_patch_mu0.8_ripple_b100_s30_v100 | 43% | 100% | 77% | 7.0% | 1.0% |
| p_rough10-30_s301_ripple_b100_s30_v100 | 45% | 100% | 83% | 6.4% | 2.5% |
