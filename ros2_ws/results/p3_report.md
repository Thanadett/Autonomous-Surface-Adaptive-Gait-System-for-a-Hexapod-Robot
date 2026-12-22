# P3: ablation ของ context (gait_fast90.yaml)

ข้อมูล `results/p2_data_fast90`: ใช้ 748 trial, 55 พื้น, ตัดออก 0 (context/reward ไม่ครบ), ไถลเกิน 1.25 เท่าของความเร็วสั่ง 7

## เว้นทีละพื้น

| feature | regret (95% CI) | Gait ถูก | RMSE | regret − terrain (95% CI) |
|---|---|---|---|---|
| none | 0.072 (0.017–0.157) | 60% | 0.363 | -0.039 (-0.063 ถึง -0.017) |
| terrain | 0.111 (0.052–0.198) | 49% | 0.238 | – |
| +probe | 0.087 (0.030–0.173) | 64% | 0.231 | -0.024 (-0.041 ถึง -0.009) |
| +random | 0.095 (0.052–0.165) | 48% | 0.268 | -0.016 (-0.043 ถึง +0.007) |
| tripod ตายตัว | 0.087 (0.022–0.173) | 58% | | |
| ripple ตายตัว | 0.085 (0.062–0.111) | 36% | | |
| wave ตายตัว | 0.142 (0.118–0.166) | 5% | | |

## เว้นทีละค่า μ

| feature | regret (95% CI) | Gait ถูก | RMSE | regret − terrain (95% CI) |
|---|---|---|---|---|
| none | 0.086 (0.063–0.112) | 33% | 0.461 | -0.024 (-0.081 ถึง +0.008) |
| terrain | 0.110 (0.062–0.190) | 40% | 0.371 | – |
| +probe | 0.116 (0.067–0.197) | 40% | 0.363 | +0.006 (+0.001 ถึง +0.014) |
| +random | 0.106 (0.063–0.174) | 40% | 0.376 | -0.004 (-0.016 ถึง +0.004) |
| tripod ตายตัว | 0.087 (0.022–0.173) | 58% | | |
| ripple ตายตัว | 0.085 (0.062–0.111) | 36% | | |
| wave ตายตัว | 0.142 (0.118–0.166) | 5% | | |

## Learning curve (terrain, เว้นทีละพื้น)

| สัดส่วนข้อมูล | RMSE | regret |
|---|---|---|
| 25% | 0.289 | 0.095 |
| 50% | 0.267 | 0.102 |
| 75% | 0.252 | 0.112 |
| 100% | 0.238 | 0.111 |

75→100%: RMSE ดีขึ้น 5.4% (ควรเก็บเพิ่ม)

## รายพื้น (โมเดล terrain ที่ไม่เคยเห็นพื้นนั้น)

| พื้น | เลือก | ดีที่สุด | R เฉลี่ย T/R/W |
|---|---|---|---|
| patch_mu0.4 | ripple | ripple | +0.11 / +0.15 / +0.09 |
| patch_mu0.6 | ripple | ripple | +0.09 / +0.12 / +0.05 |
| patch_mu0.8 | tripod | ripple | +0.08 / +0.12 / +0.03 |
| patch_mu1 | ripple | ripple | +0.04 / +0.09 / +0.01 |
| ramp10_mu0.5 | ripple | ripple | +0.09 / +0.11 / +0.07 |
| ramp10_mu0.8 | ripple | ripple | +0.03 / +0.06 / +0.01 |
| ramp20_mu0.5 | ripple | ripple | -0.11 / +0.02 / -0.03 |
| ramp20_mu0.8 | ripple | ripple | -0.02 / +0.00 / -0.06 |
| ramp20_mu1 | ripple | ripple | -0.07 / -0.05 / -0.07 |
| ramp30_mu0.8 | ripple | ripple | -0.15 / -0.06 / -0.11 |
| ramp30_mu1 | ripple | ripple | -0.14 / -0.10 / -0.13 |
| ramp35_mu0.8 | ripple | ripple | -0.31 / -0.15 / -0.16 |
| ramp40_mu1 | ripple | ripple | -0.96 / -0.14 / -0.23 |
| rampdn10_mu0.5 | ripple | tripod | +0.18 / +0.09 / +0.04 |
| rampdn10_mu0.8 | ripple | tripod | +0.07 / +0.06 / -0.00 |
| rampdn20_mu0.5 | ripple | tripod | +0.18 / +0.12 / +0.00 |
| rampdn20_mu0.8 | tripod | tripod | +0.08 / +0.06 / +0.01 |
| rampdn20_mu1 | tripod | tripod | +0.07 / +0.04 / -0.06 |
| rampdn30_mu0.8 | tripod | tripod | +0.16 / +0.02 / -0.05 |
| rampdn30_mu1 | tripod | tripod | +0.09 / +0.02 / -0.06 |
| rampdn35_mu0.8 | tripod | ripple | -0.94 / +0.00 / -0.08 |
| rampdn40_mu1 | tripod | wave | -2.00 / -0.53 / -0.10 |
| rough10-20_s101 | ripple | tripod | -0.03 / -0.22 / -0.28 |
| rough10-20_s102 | ripple | tripod | -0.13 / -0.22 / -0.30 |
| rough10-20_s103 | ripple | tripod | -0.09 / -0.21 / -0.25 |
| rough10-20_s104 | ripple | tripod | -0.03 / -0.19 / -0.25 |
| rough10-20_s105 | ripple | tripod | +0.04 / -0.17 / -0.22 |
| rough10-20_s106 | ripple | tripod | -0.04 / -0.18 / -0.21 |
| rough10-20_s107 | ripple | tripod | +0.02 / -0.18 / -0.31 |
| rough10-20_s108 | ripple | tripod | +0.02 / -0.18 / -0.25 |
| rough10-20_s109 | ripple | tripod | -0.08 / -0.21 / -0.37 |
| rough10-20_s110 | ripple | tripod | -0.02 / -0.18 / -0.22 |
| rough10-20_s131 | ripple | tripod | -0.08 / -0.26 / -0.33 |
| rough10-30_s101 | tripod | tripod | -0.28 / -0.49 / -0.56 |
| rough10-30_s102 | tripod | tripod | -0.34 / -0.52 / -0.56 |
| rough10-30_s103 | tripod | tripod | -0.47 / -0.58 / -0.67 |
| rough10-30_s104 | tripod | ripple | -0.48 / -0.37 / -0.53 |
| rough10-30_s105 | ripple | tripod | -0.18 / -0.24 / -0.35 |
| rough10-30_s106 | ripple | tripod | -0.34 / -0.43 / -0.43 |
| rough10-30_s107 | ripple | tripod | -0.40 / -0.50 / -0.57 |
| rough10-30_s108 | ripple | tripod | -0.07 / -0.28 / -0.38 |
| rough10-30_s109 | tripod | wave | -0.53 / -0.73 / -0.43 |
| rough10-30_s110 | tripod | tripod | -0.21 / -0.34 / -0.41 |
| rough10-30_s132 | tripod | tripod | -0.54 / -0.54 / -0.79 |
| rough10-40_s101 | ripple | ripple | -0.78 / -0.76 / -0.84 |
| rough10-40_s102 | ripple | ripple | -0.93 / -0.84 / -1.01 |
| rough10-40_s103 | ripple | tripod | -0.71 / -0.82 / -0.79 |
| rough10-40_s104 | ripple | ripple | -0.75 / -0.71 / -0.91 |
| rough10-40_s105 | tripod | tripod | -0.42 / -0.48 / -0.55 |
| rough10-40_s106 | ripple | wave | -0.71 / -0.79 / -0.67 |
| rough10-40_s107 | ripple | tripod | -0.53 / -0.68 / -0.84 |
| rough10-40_s108 | ripple | tripod | -0.45 / -0.64 / -0.60 |
| rough10-40_s109 | ripple | ripple | -0.64 / -0.62 / -0.87 |
| rough10-40_s110 | ripple | ripple | -0.64 / -0.64 / -0.64 |
| rough10-40_s133 | ripple | tripod | -0.69 / -0.74 / -0.81 |
