# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-15 17:38:16; seed 2; course 0.3 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_mu050_a00p0 | 25 | 1/1 (100%) | 0 | 16.7 ± 0.0 | 67 ± 0 | 100.4 ± 0.0 | 100.9 ± 0.0 | 129.7 ± 0.0 | 99.7 ± 0.0 | 3.85 ± 0.00 | 3.16 ± 0.00 | 0.43 ± 0.00 | 0.25 ± 0.00 | 1.09 ± 0.00 | 0.20 ± 0.00 | 0.02 ± 0.00 | 0.7 ± 0.0 |
| wave_mu100_a00p0 | 24 | 1/1 (100%) | 0 | 24.3 ± 0.0 | 99 ± 0 | 109.8 ± 0.0 | 111.1 ± 0.0 | 143.6 ± 0.0 | -4.2 ± 0.0 | 5.22 ± 0.00 | 3.69 ± 0.00 | 2.87 ± 0.00 | 3.63 ± 0.00 | 1.12 ± 0.00 | 0.13 ± 0.00 | 0.28 ± 0.00 | 2.4 ± 0.0 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_mu050_a00p0 | 7% | 13% | 11% | 28% | 100% | 71% |
| wave_mu100_a00p0 | 27% | 17% | 27% | 85% | 100% | 100% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_mu050_a00p0 | 28% | 56% | 45% | 0.1% | 0.0% |
| wave_mu100_a00p0 | 16% | 100% | 100% | 14.2% | 17.6% |

## Ramp ladder: successes / trials per ramp angle (climb = at least 2/3; the first failing angle stops the ladder)

| Group | 0° | Steepest climbed | First failed |
|---|---:|---:|---:|
| tripod_mu050 | 1/1 | - | 0° |
| wave_mu100 | 1/1 | - | 0° |
