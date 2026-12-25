# ร่าง abstract IS-PAIR 2027 ฉบับแก้ (19 ธ.ค. 2569)

สถานะ: **ส่ง abstract แล้ว** (ผู้ใช้แจ้ง 24 ธ.ค. 2569; ไฟล์นี้คือร่าง 19 ธ.ค. ยังไม่ได้เทียบกับฉบับที่ส่งจริง) – ผู้ใช้ตกลง 19 ธ.ค. ให้เขียน abstract ด้วยผลชุดปัจจุบัน (ไม่ทดลองยืนยัน AI vs Ripple เพิ่ม)
แทนที่ข้อ "AI / decision layer → future work" ใน `2026-12-16_ispair_abstract_guidance.md`: decision layer มีผลในการจำลองแล้ว เขียนเป็น **ผลเบื้องต้นในการจำลอง** ได้ (CNN ยังเป็นงานต่อไป)
ผลที่อ้าง: `2026-12-15_ispair_sim_s_series.md` (S1/S2/S6), `2026-12-18_ai_gazebo_pipeline.md` (ai_collect, ai_model, ai_course)
ร่างเดิม: `~/Downloads/IS-PAIR2027_Abstract_Hexapod_Adaptive_Gait_preview.pdf`

---

**Title:** Insect-Inspired Adaptive Gait Selection for a Hexapod Robot: Friction-Limited Slope Climbing, Gait-Dependent Stability and a Learned Gait Selector in Simulation

**Keywords:** hexapod robot, adaptive gait selection, bio-inspired locomotion, contextual bandit, stability margin, posture control, simulation.

**Abstract**

Insects do not commit to a single inter-leg coordination pattern. They shift between tripod-like coordination at high speed and slower, wave-like coordination that keeps more legs on the ground when speed is low or footing is uncertain [1, 2]. Most hexapod robots, in contrast, walk with one pre-selected gait and therefore give up either speed or stability on every terrain. We present an insect-inspired adaptive gait selection framework for an 18-degree-of-freedom hexapod robot, a simulation study of the trade-offs on which the choice of gait must be based, and a first evaluation of a learned gait selector on courses where the terrain changes along the way.

The robot (4.4 kg, weighed) is driven by 18 TD-8135MG servomotors through a serial servo controller without position feedback and runs ROS 2 on a Raspberry Pi 5, with a front-mounted depth camera (Intel RealSense D435i) and a nine-axis inertial measurement unit (ICM-20948). A two-layer architecture separates decision from execution. The execution layer generates Tripod, Ripple and Wave gaits, computes joint angles by analytic inverse kinematics and levels the body with an IMU-based posture controller. The decision layer estimates the terrain ahead from the depth point cloud (slope, cross-slope, roughness and step height from a robust plane fit) and selects the gait, body height, step height and speed with an offline contextual bandit: a kernel-regression model of a reward that weights speed, normalized energy stability margin, foot slip and cost of transport equally, with a fixed penalty for a fall, and that chooses the action with the best lower confidence bound.

All experiments were run in Gazebo Harmonic with a model constrained to the physical robot: calibrated joint ranges, body height at least 85 mm, step height at most 35 mm, a 50 Hz control loop and the measured servo speed limit. Ramps were climbed in 5° steps at friction coefficients μ = 0.5, 0.8 and 1.0 with three trials per angle. For the decision layer, 362 trials on flat ground, uphill ramps of 15–50° and rough ground of random 10–30 mm blocks were collected and the model was trained on them. It was then compared with fixed Tripod, Ripple and Wave gaits and a rule-based selector on two pre-defined mixed courses of 2.2–2.9 m (flat, rough, flat and a 28° ramp; and a 20° ramp, flat, rough and flat), five trials per policy and course, with the success criterion fixed before the runs.

Every gait climbed the same maximum angle, 25°, 35° and 40° for μ = 0.5, 0.8 and 1.0, and failed at the next step by sliding, just above the friction limit atan μ, while the stability margin was still positive (Fig. 1). The gaits differed in how safely they climbed: the margin fell by 2.0–2.3 mm per degree, Wave kept 8–10 mm more margin than Tripod at every angle, and near the limit Tripod slipped about 1.25 mm per stance against 0.5–0.8 mm for Ripple and Wave. On flat ground Tripod walked at 103 mm/s, four times as fast as Wave, and the training data showed that the lowest body height (85 mm) gave Tripod its best reward. In held-out-terrain validation, the learned model chose the best observed gait on 83% of 18 terrains. On the mixed courses the selector switched gait in every trial and finished all ten runs. It had the highest mean reward on both courses and outperformed the rule-based selector, Tripod and Wave (p ≤ 0.048, Welch t-test), which stalled on the rough or steep sections in most runs. Ripple, which also finished every run, was the strongest fixed gait; the selector's advantage over it (+0.05 and +0.09 in reward, 64 versus 44 mm/s on the second course) did not reach significance with five trials (p = 0.54 and 0.08).

The results show that on slopes the friction coefficient, not the gait, sets how steep the robot can climb, whereas the gait sets the margin, slip and speed with which it climbs; a gait selector should therefore be judged by these quantities rather than by success alone. A learned selector that uses only geometric terrain features already matches or exceeds the best fixed gait on mixed terrain in simulation. The study is limited by rigid-contact simulation, assumed friction values, an assumed servo time constant and a blind footstep planner, which could not cross obstacles above 10 mm or the crest of a ramp steeper than about 20°. Future work will replace the geometric features with a convolutional network on depth images, add foot-contact sensing for foothold adaptation, and train and test the selector on the physical robot, which already walks and switches gait under teleoperation, on six indoor surfaces.

**Fig. 1 (เดิม `s2_slope_margin`).** Simulated ramp climbing under real-robot constraints (4.4 kg, 25 mm/s, posture control on). (a) Minimum static stability margin versus ramp angle for μ = 1.0; dashed lines mark the sliding limit atan μ for the tested friction coefficients; every gait failed at the first 5° step above it. (b) Mean foot slip per stance phase.

---

## หมายเหตุสำหรับผู้ใช้
- จำนวนคำส่วน Abstract ≈ 770 คำ (≥ 500 ตามข้อกำหนด) – ตรวจด้วย `wc -w` หลังวางในเทมเพลต
- **รูป/ตารางได้ 1 อัน**: ร่างนี้คง Fig. 1 (ทางลาด) และใส่ผล AI ในเนื้อความ; ทางเลือกคือเปลี่ยนเป็น Table 1 ผลเส้นทาง (AI / Rule / Tripod / Ripple / Wave × เส้นทาง A/B: reward เฉลี่ย และจำนวนที่ผ่าน) แล้วย้ายผลทางลาดไปเนื้อความ – ถ้า AI เป็นจุดขายหลัก ตารางนี้ชัดกว่า
- สิ่งที่ตัดจากร่างเดิม: Limit Switch (ยังไม่ติดตั้ง → future work), มวล 4.15 → 4.4 kg, ผล E1–E5 และ Table 1 เดิม (ไม่มีข้อจำกัดหุ่นจริง), IK 64 µs (ใส่กลับได้ 1 ประโยคถ้าคำเหลือ), cycle time ของ Gait
- ข้อความที่ **ห้าม** เขียน: AI ดีกว่าทุก Gait ตายตัวอย่างมีนัยสำคัญ (ไม่ผ่านเทียบ Ripple), ใช้ CNN แล้ว (ยังใช้ plane fit), ฝึกจากหุ่นจริง (ข้อมูลฝึกมาจาก sim)
- ต้องตอบได้ถ้าถูกถาม: เส้นทางเดิมแผน A (ลาด 30° → ยอดราบ) เปลี่ยนเพราะ planner แบบ blind ข้ามยอดลาดชันไม่ได้ทุก Gait; ประโยค "crest of a ramp steeper than about 20°" มาจาก check run (25° ติด, 20° → 10° ผ่าน)
- "matches or exceeds" ใช้ได้เพราะค่าเฉลี่ยสูงกว่า Ripple ทั้งสองเส้นทางแต่ไม่มีนัยสำคัญ – ไม่ใช้ "outperforms" กับ Ripple
- ยังต้องใส่อีเมลอาจารย์ก่อนส่ง (20 ธ.ค. 23:59)
