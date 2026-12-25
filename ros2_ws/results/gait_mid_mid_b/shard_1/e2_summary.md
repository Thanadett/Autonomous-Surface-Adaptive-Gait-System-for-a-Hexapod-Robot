# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:59:47; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 2.2, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 46 | 3/3 (100%) | 0 | 48.0 ± 0.0 | 105 ± 0 | 78.2 ± 0.3 | 80.6 ± 0.1 | 129.7 ± 0.9 | -161.9 ± 143.8 | 4.73 ± 0.02 | 3.78 ± 0.01 | 1.51 ± 0.06 | 1.81 ± 0.17 | 0.93 ± 0.02 | 0.46 ± 0.30 | 18.33 ± 0.01 | 5.4 ± 1.8 |
| p_rough10-30_s302_ripple_b100_s30_v100 | 46 | 3/3 (100%) | 0 | 40.1 ± 0.6 | 87 ± 1 | -90.5 ± 115.4 | -9.8 ± 2.8 | 58.8 ± 8.1 | -153.5 ± 79.5 | 3.49 ± 0.10 | 2.81 ± 0.04 | 4.44 ± 1.20 | 5.04 ± 1.20 | 1.74 ± 0.14 | 0.93 ± 0.09 | 2.02 ± 0.06 | -147.9 ± 30.2 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 45% | 82% | 93% | 100% | 100% | 100% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 96% | 97% | 100% | 102% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 24% | 88% | 81% | 0.1% | 0.1% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 33% | 100% | 82% | 13.6% | 1.1% |
