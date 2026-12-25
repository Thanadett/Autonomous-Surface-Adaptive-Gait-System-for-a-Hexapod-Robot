# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-24 14:55:54; seed 2; course 1.0 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.43, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 91 | 3/3 (100%) | 0 | 98.2 ± 0.1 | 108 ± 0 | 82.1 ± 0.4 | 85.6 ± 0.3 | 129.1 ± 0.6 | -180.7 ± 173.2 | 5.12 ± 0.02 | 3.14 ± 0.01 | 3.49 ± 0.22 | 5.55 ± 0.39 | 1.18 ± 0.01 | 0.42 ± 0.07 | 18.33 ± 0.00 | 1.4 ± 1.5 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 72% | 100% | 100% | 101% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_rampdn20_mu0.8_ripple_b100_s30_v100 | 53% | 89% | 83% | 0.1% | 0.0% |
