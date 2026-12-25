# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:55:37; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.43, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 91 | 3/3 (100%) | 0 | 94.3 ± 0.2 | 104 ± 0 | 57.7 ± 0.2 | 60.7 ± 0.7 | 102.2 ± 0.4 | -158.4 ± 146.8 | 3.88 ± 0.01 | 3.13 ± 0.00 | 2.98 ± 0.19 | 2.64 ± 0.33 | 0.98 ± 0.00 | 0.26 ± 0.16 | 18.33 ± 0.01 | 0.4 ± 0.7 |
| p_rough10-30_s302_ripple_b100_s30_v100 | 91 | 3/3 (100%) | 0 | 78.9 ± 2.7 | 87 ± 3 | -13.6 ± 1.5 | -5.7 ± 2.7 | 73.0 ± 2.3 | -115.2 ± 20.4 | 3.37 ± 0.05 | 2.87 ± 0.00 | 4.99 ± 0.29 | 5.02 ± 0.36 | 1.53 ± 0.17 | 1.12 ± 0.05 | 1.51 ± 0.06 | -45.7 ± 44.4 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 55% | 81% | 88% | 66% | 100% | 100% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 60% | 69% | 100% | 102% | 103% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_ramp20_mu0.8_ripple_b100_s30_v100 | 21% | 82% | 71% | 0.1% | 0.1% |
| p_rough10-30_s302_ripple_b100_s30_v100 | 46% | 100% | 88% | 9.1% | 3.0% |
