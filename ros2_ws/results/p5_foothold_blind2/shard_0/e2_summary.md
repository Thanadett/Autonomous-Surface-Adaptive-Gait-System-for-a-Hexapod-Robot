# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 12:42:16; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 104 | 6/6 (100%) | 0 | 106.8 ± 0.1 | 103 ± 0 | 71.6 ± 0.2 | 74.7 ± 0.4 | 106.9 ± 1.4 | -191.0 ± 133.8 | 3.46 ± 0.04 | 3.05 ± 0.03 | 3.92 ± 0.36 | 2.65 ± 0.27 | 1.09 ± 0.01 | 0.13 ± 0.02 | 0.20 ± 0.05 | 0.4 ± 2.4 |
| tripod_obst30_s35 | 104 | 4/6 (67%) | 0 | 61.0 ± 13.5 | 59 ± 13 | -59.5 ± 57.9 | -3.1 ± 3.8 | 79.5 ± 17.9 | -282.6 ± 24.5 | 3.49 ± 0.26 | 2.96 ± 0.24 | 10.05 ± 1.75 | 9.69 ± 1.85 | 3.30 ± 0.42 | 1.67 ± 0.24 | 2.81 ± 0.18 | 75.5 ± 190.4 |
| ripple_flat_s35 | 56 | 6/6 (100%) | 0 | 58.4 ± 0.0 | 105 ± 0 | 101.6 ± 0.1 | 104.6 ± 0.2 | 121.7 ± 0.3 | -276.8 ± 23.6 | 4.29 ± 0.01 | 3.67 ± 0.08 | 1.55 ± 0.28 | 2.14 ± 0.41 | 1.09 ± 0.02 | 0.31 ± 0.03 | 0.38 ± 0.08 | 1.1 ± 1.0 |
| ripple_obst30_s35 | 56 | 0/6 (0%) | 0 | 16.3 ± 6.7 | 29 ± 12 | -103.9 ± 1.1 | -14.7 ± 0.9 | 25.5 ± 4.1 | -286.7 ± 19.4 | 3.05 ± 0.07 | 2.51 ± 0.09 | 5.23 ± 0.69 | 5.48 ± 0.58 | 8.03 ± 2.99 | 1.91 ± 0.02 | 4.43 ± 0.16 | -10.2 ± 38.5 |
| wave_flat_s35 | 22 | 6/6 (100%) | 0 | 23.4 ± 0.0 | 105 ± 0 | 117.1 ± 0.1 | 119.6 ± 0.1 | 146.6 ± 0.2 | -275.4 ± 35.6 | 5.14 ± 0.00 | 4.08 ± 0.05 | 0.79 ± 0.10 | 0.95 ± 0.12 | 1.14 ± 0.01 | 0.22 ± 0.03 | 0.15 ± 0.03 | 3.0 ± 1.3 |
| wave_obst30_s35 | 22 | 6/6 (100%) | 0 | 17.1 ± 1.0 | 76 ± 4 | -105.9 ± 29.2 | -10.8 ± 1.7 | 59.7 ± 4.6 | -287.8 ± 16.6 | 3.69 ± 0.09 | 2.86 ± 0.09 | 2.35 ± 0.51 | 2.56 ± 0.53 | 2.77 ± 0.26 | 1.11 ± 0.02 | 4.34 ± 0.20 | -37.5 ± 59.9 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 62% | 88% | 98% | 101% | 100% | 99% |
| tripod_obst30_s35 | 99% | 163% | 104% | 104% | 397% | 104% |
| ripple_flat_s35 | 55% | 100% | 100% | 87% | 100% | 100% |
| ripple_obst30_s35 | 95% | 102% | 100% | 103% | 136% | 105% |
| wave_flat_s35 | 60% | 100% | 100% | 83% | 100% | 100% |
| wave_obst30_s35 | 100% | 123% | 102% | 102% | 121% | 104% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 46% | 72% | 61% | 0.2% | 0.0% |
| tripod_obst30_s35 | 76% | 100% | 98% | 11.5% | 10.0% |
| ripple_flat_s35 | 40% | 100% | 89% | 8.0% | 1.5% |
| ripple_obst30_s35 | 36% | 100% | 90% | 17.1% | 1.7% |
| wave_flat_s35 | 28% | 98% | 91% | 4.9% | 2.4% |
| wave_obst30_s35 | 31% | 100% | 87% | 15.4% | 2.0% |
