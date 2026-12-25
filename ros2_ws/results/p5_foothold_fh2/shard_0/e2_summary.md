# E2 - basic gaits on flat ground (chapter 4.1.2)

- Generated 2026-12-22 11:53:02; seed 2; course 0.8 m, success = goal within 2.0 x nominal time without a fall (|roll|/|pitch| > 30.0°, z < 60 mm)
- Mass 4.400 kg; cycle times {'tripod': 1.25, 'ripple': 1.68, 'wave': 3.15}; metrics exclude the warm-up (1 gait cycle); Mean ± SD (sample SD) over all trials of a condition
- Ground truth only (OdometryPublisher, joint states, contact and joint F/T sensors); slip = sliding of the foot contact point per stance, centre slip = ball-centre displacement

| Condition | Cmd (mm/s) | Success | Falls | Speed (mm/s) | Speed / cmd (%) | SSM min (mm) | SSM p5 (mm) | SSM mean (mm) | SSM min, contact only (mm) | Support feet | Feet in contact | Slip/stance (mm) | Centre slip (mm) | CoT | Roll RMS (°) | Pitch RMS (°) | Lateral drift (mm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 104 | 6/6 (100%) | 0 | 106.7 ± 0.4 | 103 ± 0 | 71.5 ± 0.2 | 75.0 ± 0.5 | 107.2 ± 0.9 | -196.6 ± 138.2 | 3.46 ± 0.03 | 3.01 ± 0.06 | 3.42 ± 0.91 | 2.39 ± 0.78 | 1.09 ± 0.01 | 0.11 ± 0.03 | 0.17 ± 0.06 | 1.2 ± 3.2 |
| tripod_obst30_s35 | 104 | 3/6 (50%) | 0 | 41.1 ± 30.7 | 40 ± 29 | -122.9 ± 53.6 | -6.8 ± 5.8 | 78.7 ± 13.2 | -269.2 ± 29.0 | 3.59 ± 0.10 | 2.94 ± 0.09 | 10.69 ± 4.22 | 9.97 ± 3.97 | 13.11 ± 25.29 | 2.18 ± 0.79 | 2.36 ± 0.85 | 2.1 ± 647.5 |
| ripple_flat_s35 | 56 | 6/6 (100%) | 0 | 57.4 ± 0.0 | 103 ± 0 | 10.0 ± 1.9 | 103.6 ± 1.0 | 120.5 ± 1.3 | -278.7 ± 15.0 | 4.28 ± 0.02 | 3.34 ± 0.04 | 1.25 ± 0.08 | 1.16 ± 0.06 | 1.09 ± 0.02 | 0.20 ± 0.05 | 0.22 ± 0.02 | 1.8 ± 2.0 |
| ripple_obst30_s35 | 56 | 6/6 (100%) | 0 | 49.4 ± 7.2 | 89 ± 13 | -72.5 ± 52.5 | -7.7 ± 3.7 | 66.5 ± 6.9 | -295.6 ± 9.7 | 3.58 ± 0.10 | 2.72 ± 0.14 | 3.16 ± 1.47 | 3.51 ± 1.43 | 1.72 ± 0.38 | 1.71 ± 0.88 | 2.17 ± 0.14 | -95.2 ± 216.8 |
| wave_flat_s35 | 22 | 6/6 (100%) | 0 | 23.1 ± 0.1 | 103 ± 0 | 63.4 ± 50.1 | 119.4 ± 0.2 | 146.7 ± 0.4 | -295.9 ± 2.0 | 5.14 ± 0.00 | 3.61 ± 0.07 | 0.60 ± 0.08 | 0.65 ± 0.09 | 1.32 ± 0.05 | 0.15 ± 0.02 | 0.12 ± 0.01 | -0.1 ± 4.4 |
| wave_obst30_s35 | 22 | 6/6 (100%) | 0 | 20.5 ± 0.2 | 92 ± 1 | -90.1 ± 91.1 | -1.1 ± 2.1 | 82.4 ± 8.8 | -297.9 ± 4.2 | 3.92 ± 0.18 | 2.86 ± 0.04 | 1.63 ± 0.27 | 1.73 ± 0.26 | 2.15 ± 0.08 | 1.12 ± 0.40 | 2.11 ± 0.72 | -13.0 ± 34.8 |

Peak joint speed / torque in % of the servo limit (3.65 rad/s, 3.29 N·m at 6.0 V; max over the trials of the condition):

| Condition | ω coxa | ω femur | ω tibia | τ coxa | τ femur | τ tibia |
|---|---:|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 50% | 87% | 99% | 101% | 101% | 99% |
| tripod_obst30_s35 | 100% | 100% | 100% | 105% | 106% | 104% |
| ripple_flat_s35 | 59% | 100% | 100% | 77% | 101% | 101% |
| ripple_obst30_s35 | 100% | 100% | 100% | 104% | 105% | 104% |
| wave_flat_s35 | 56% | 100% | 100% | 98% | 102% | 100% |
| wave_obst30_s35 | 100% | 100% | 100% | 102% | 103% | 102% |

Joint torque p95 in % of the limit (mean over trials) and fraction of samples at the limit (>= 98 %) - the peak above is often a single touch-down sample:

| Condition | τ p95 coxa | τ p95 femur | τ p95 tibia | femur at limit | tibia at limit |
|---|---:|---:|---:|---:|---:|
| tripod_flat_s35 | 46% | 72% | 61% | 0.2% | 0.0% |
| tripod_obst30_s35 | 90% | 100% | 100% | 7.6% | 7.9% |
| ripple_flat_s35 | 41% | 100% | 90% | 10.8% | 1.7% |
| ripple_obst30_s35 | 49% | 100% | 86% | 10.4% | 2.4% |
| wave_flat_s35 | 27% | 100% | 92% | 11.9% | 2.4% |
| wave_obst30_s35 | 38% | 100% | 94% | 12.0% | 3.5% |
