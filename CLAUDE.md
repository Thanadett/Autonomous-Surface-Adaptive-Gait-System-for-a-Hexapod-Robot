# CLAUDE.md – Hexapod Adaptive Gait (โครงงานที่ 09/2569)

ไฟล์นี้ให้ Claude Code (CLI) และ Claude app (ผ่าน GitHub sync) ใช้บริบทเดียวกัน
**แหล่งข้อมูลหลักร่วมกัน (single source of truth) คือโฟลเดอร์ `docs/project_notes/` ใน repo นี้**
เก็บเฉพาะเอกสารสำคัญต่อการพัฒนาระบบและการทดลอง ซิงก์ล่าสุด: 14 ธ.ค. 2569

## กฎสำหรับ Claude (ทั้ง CLI และ app)
1. ก่อนตอบเรื่องแผนการทดลอง พารามิเตอร์หุ่น หรือผลการจำลอง ให้อ่านไฟล์ที่เกี่ยวข้องใน `docs/project_notes/` ก่อน ห้ามเดาจากความจำ
2. เมื่อมีการตัดสินใจสำคัญใหม่หรือแผนเปลี่ยน ให้แก้ไฟล์ใน `docs/project_notes/` (หรือเพิ่มไฟล์ใหม่ชื่อ `YYYY-MM-DD_หัวข้อ.md`) และอัปเดตตาราง "สถานะล่าสุด" ด้านล่าง
3. ถ้าข้อมูลในโค้ดขัดกับเอกสาร ให้แจ้งผู้ใช้ ไม่แก้เอกสารหรือโค้ดเองโดยไม่ถาม
4. ข้อมูลที่ไม่พอ (สเปกฮาร์ดแวร์ พารามิเตอร์โมเดล ข้อจำกัดอุปกรณ์) ให้ถามกลับก่อนเสมอ
5. ถ้าเอกสารขัดกัน ให้ถือฉบับที่ใหม่กว่า (เช่น Core/Full 4 ธ.ค. แทนจำนวน trial ใน H0–H8 1 ธ.ค.)

## บริบทโปรเจกต์
- นักศึกษาปี 4 วิศวกรรมหุ่นยนต์และปัญญาประดิษฐ์ อาจารย์ที่ปรึกษา อ.ดร.พงศ์ศิริ บริจินดากุล
- Hexapod ที่สลับท่าเดินแบบปรับตัวได้แบบเรียลไทม์ (Tripod / Ripple / Wave) ตามภูมิประเทศ
- เซนเซอร์: Depth Camera (D435i), IMU (ICM20948 + LPS22HB ผ่าน Pico 2W; แทน BNO055 ตั้งแต่ 10 ธ.ค.), Limit Switch ปลายขา 6 ข้าง (ยังไม่ติดตั้ง); คอมพิวเตอร์ RPi 5 (ช่วงทดลองแรกรันบนโน้ตบุ๊ก)
- ขับเซอร์โว: TD-8135MG × 18 ผ่านบอร์ด servo 24 ช่อง V3.0 (UART 115200, open loop; แทน PCA9685 ตั้งแต่ 10 ธ.ค.); ควบคุม manual ด้วยคีย์บอร์ด (ค่าเริ่มต้น) หรือจอย Xbox
- AI: CNN (รับรู้พื้นจาก Depth) + RL (contextual bandit / offline RL) เลือก Gait, ความสูงลำตัว, ความสูงยกเท้า, ความเร็ว; ระดับข้อต่อใช้ Gait generator + analytic IK
- โทน: ภาษาทางการ คงศัพท์เทคนิคภาษาอังกฤษ; โค้ดแยกโมดูล (sensor interface / gait controller / decision model) และระบุข้อควรระวังด้าน real-time/latency

## สถานะล่าสุด (18 ธ.ค. 2569)
| เรื่อง | สถานะ | ไฟล์ |
|---|---|---|
| แบบจำลองหุ่น / พารามิเตอร์ฮาร์ดแวร์ | ใช้งาน (บางค่ายังรอวัดจริง) | `docs/project_notes/2026-09-25_urdf_parameters.md` |
| การจำลอง E1–E5 | เสร็จ (395 trial ไม่ล้ม) | `docs/project_notes/2026-09-28_simulation_results_E1-E5.md` |
| ความต้องการระบบ AI | ตกลงแล้ว 1 ธ.ค. | `docs/project_notes/2026-12-01_ai_requirements.md` |
| แผนการทดลองฮาร์ดแวร์ H0–H8 (รายละเอียด H1–H3) | ร่าง, อยู่ใน Sheet | `docs/project_notes/2026-12-01_hardware_plan_H0-H8.md` |
| แผนข้อมูลฝึก AI / ลดจำนวน trial | ข้อเสนอ | `docs/project_notes/2026-12-04_ai_data_plan.md` |
| **แผนฮาร์ดแวร์ฉบับแนะนำ Core/Full (ล่าสุด, รวม H3b)** | Sheet Core + Full สร้างแล้ว, ค่า [ข้อเสนอ] รอยืนยัน | `docs/project_notes/2026-12-04_hardware_plan_core_full.md` |
| **ฮาร์ดแวร์ชุดปัจจุบัน + ขั้นแรกของหุ่นจริง (manual control)** | calibrate ครบ 18 ข้อต่อ, ใช้งานได้บนหุ่นจริงแล้ว (12 ธ.ค.) ด้วย teleop คีย์บอร์ด (`g`/`t` เปลี่ยน gait); ข้อจำกัดหุ่นจริง: ลำตัว ≥ 85 mm, ยกเท้า ≤ 35 mm; USB ของบอร์ดหลุดตอนเดิน (EMI) จึง**ใช้ ESP32 → UART 115200 เป็นค่าเริ่มต้น เดินได้ไม่หลุด** (`esp32_servo_bridge/`); `max_velocity` 3.3 rad/s (branch `p6-manual-hardware`); **14 ธ.ค.: ต่อ UART ของ RPi 5 (GPIO14 ขา 8 → RX บอร์ด, `/dev/ttyAMA0`) แล้ว + Pico IMU บน RPi 5; ติดตั้งบน RPi 5 แล้ว `check_rpi5.sh` ผ่าน IMU ส่ง ~50 Hz; ยังไม่ได้สั่ง servo จาก RPi 5**; **15 ธ.ค.: รัน `rpi5.launch.py` ครบชุดแล้ว; IMU แกนตรงลำตัว บอร์ดเอียง roll −4.5° / pitch −5.0° ชดเชยใน `real.launch.py` + `state_estimator` (`mount_rpy`)**; **15 ธ.ค.: กำลังแก้ femur ให้ยกได้ +90°, ลดน้ำหนักขา (ขนาดเท่าเดิม), servo ~7.2 V — ค่าในโมเดล/calibration ยังเป็นของเดิม รอวัดจริง**; **15 ธ.ค.: ชั่งมวลรวมได้ 4.4 kg และปรับ URDF เป็น 4.4 kg แล้ว (`measured_total_kg` ใน `mass_budget.yaml`; แบบจะปรับอีก)** | `docs/project_notes/2026-12-10_hardware_bringup.md` |
| **การจำลองชุด S (ฉบับย่อ) สำหรับ IS-PAIR 2027 (ส่ง abstract 20 ธ.ค.)** | **รันเสร็จ 16 ธ.ค.: ทางลาด – ทุก Gait ขึ้นได้ถึงมุมใต้ atan μ เท่ากัน (25/35/40° ที่ μ 0.5/0.8/1.0) แต่ Wave มี SSM มากกว่า Tripod 8–10 mm และ Tripod ไถลมากกว่า; สิ่งกีดขวาง ≤ 10 mm (blind)**; ตั้งค่า 15 ธ.ค. (branch `sim-ispair-s-lite`): โหมด `real_constraints` (4.4 kg, ช่วงข้อต่อ calibration, ลำตัว ≥ 85 / ยก ≤ 35 mm, 50 Hz, slew 3.3 rad/s + หน่วง 20 ms, τ servo สมมติ 0.03 s); S2 ทางลาดไล่มุมจนขึ้นไม่ได้ × μ 0.5/0.8/1.0, S1 พื้นราบ, S6 สิ่งกีดขวาง; world ใหม่ `lab_arena.sdf`; ใช้เฉพาะผลจำลอง, แก้ abstract หลังได้ผล | `docs/project_notes/2026-12-15_ispair_sim_s_series.md` |
| **ร่าง abstract IS-PAIR 2027 ฉบับแก้ (มีผล AI ในการจำลอง)** | ร่าง 19 ธ.ค.: ผู้ใช้ตกลงเขียนด้วยผลชุดปัจจุบัน; ทางลาด (S2) + พื้นราบ + AI selector บนเส้นทางพื้นต่อกัน (เฉลี่ยสูงสุด แต่เทียบ Ripple ไม่มีนัยสำคัญ); แทนข้อ "AI เป็น future work" ในแนวทาง 16 ธ.ค.; รอใส่อีเมลอาจารย์ + เลือก Fig/Table | `docs/project_notes/2026-12-19_ispair_abstract_draft.md` |
| **แนวทางแก้ abstract IS-PAIR 2027** | ข้อเสนอ 16 ธ.ค. (ยังไม่แก้ตัว abstract): ประเด็นหลักใหม่ = มุมลาดถูกจำกัดด้วยความเสียดทานเท่ากันทุก Gait แต่ Gait ต่างกันที่ SSM/การไถล/ความเร็ว; มวล 4.4 kg, Limit Switch เป็น future work, รูป `s2_slope_margin` | `docs/project_notes/2026-12-16_ispair_abstract_guidance.md` |
| **AI pipeline ใน Gazebo** | ตกลง 18 ธ.ค.: sim ใช้ตรวจ pipeline ก่อนทดลองหุ่นจริง (ข้อมูลฝึกยังมาจากหุ่นจริง); `GaitSelection.msg` มี 4 action; plane fit ก่อน CNN; reward = gate ล้ม + ถ่วงเท่ากัน (ความเร็ว/SSM/CoT); bandit numpy (ไม่ใช้ ONNX); โค้ดเสร็จบน branch `sim-ai-pipeline`; **เก็บ 220 trial (ข้าม 54); ประเมินรอบแรก (reward v1) เสร็จ; 18 ธ.ค. เปลี่ยน reward เป็น v2 = ความเร็ว+NESM+การไถล+CoT ถ่วงเท่ากัน; เก็บกริดทางลาด 72 + ซ้ำพื้นเรียบ 16 (รวม 308 trial; พื้นเรียบ Tripod 85/20 @100% ดีที่สุด p < 0.01, ทางลาด 30–40° Ripple); เปลี่ยนโมเดลเป็น kernel regression (LOTO 73%); ประเมินรอบ 2 เสร็จ 75 trial ไม่ล้ม: AI เลือก Gait ถูก 4/5 พื้น (ทางลาด 22/32° → Ripple), ชนะ rule-based บนทางลาดชัน p < 0.01, ใกล้เคียง Gait ตายตัวที่ดีที่สุด แต่ท่า (ลำตัวสูงไป/ขรุขระ) ยังเป็นจุดอ่อน; 18 ธ.ค. ค่ำ: เก็บเพิ่ม 54 (รวม 362), ฝึกใหม่ LOTO 83%, ทดลองเส้นทางพื้นต่อกัน A/B × 5 policy × n 5 เสร็จ: AI คะแนนเฉลี่ยสูงสุดทั้งสองเส้นทาง ผ่าน 10/10 ชนะ rule/Tripod/Wave p < 0.05 แต่**ไม่ผ่านเกณฑ์ล่วงหน้า** เทียบ Ripple ตายตัว (p 0.54 / 0.079)** — แผนเก็บ ≤ 274 trial (ai_collect: พื้นราบ μ 3 ค่า + ทางลาดขาขึ้น 15/30/45/50° × μ 3 ค่า + 35/40° × μ 0.8/1.0 + กริดท่าพื้นราบ 36 + พื้นขรุขระ 10–30 mm 48; ไม่มีสิ่งกีดขวาง)** แล้วฝึก + ประเมิน (ai_eval); H1–H3 แบบหยาบใน sim เตรียมไว้แต่พักไว้ | `docs/project_notes/2026-12-18_ai_gazebo_pipeline.md`, สรุป: `docs/project_notes/2026-12-19_ai_sim_experiment_summary.md` |
| เปรียบเทียบ swing trajectory 6 แบบ (matched_quintic / rectangular / trapezoidal / sinusoidal / cycloid / Bézier) ใน Gazebo | เครื่องมือ + ผลบนพื้นเรียบ (trapezoidal เร็วกว่า rectangular 57–71%); ค่าเริ่มต้นยังเป็น matched_quintic; ยังไม่ทดสอบบนหุ่นจริง | `docs/project_notes/2026-12-15_swing_profiles.md` |

เอกสารรอง (การแก้เล่ม, สไลด์นำเสนอ, IS-PAIR abstract, ประวัติการจำลองรายวัน) อยู่ใน Project บน Claude app เท่านั้น
