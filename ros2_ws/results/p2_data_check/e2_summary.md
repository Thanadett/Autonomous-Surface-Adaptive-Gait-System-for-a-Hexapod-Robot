# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-20 00:15:23; seed 2; course 0.3 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p_rough10-40_s110_wave_b115_s35_v100 | 25 | 1/1 (100%) | 0 | 20.1 ± 0.0 | 80 ± 0 | -22.6 ± 0.0 | -4.6 ± 0.0 | 55.4 ± 0.0 | -239.1 ± 0.0 | 3.31 ± 0.00 | 2.78 ± 0.00 | 3.36 ± 0.00 | 3.41 ± 0.00 | 2.36 ± 0.00 | 0.85 ± 0.00 | 2.01 ± 0.00 | 12.0 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| p_rough10-40_s110_wave_b115_s35_v100 | 54% | 92% | 100% | 101% | 104% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| p_rough10-40_s110_wave_b115_s35_v100 | 51% | 100% | 85% | 17.9% | 0.8% |
