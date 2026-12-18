# สรุปการทดลอง AI เลือก Gait ใน Gazebo (18–19 ธ.ค. 2569)

สถานะ: **เสร็จ** – สรุปจากบันทึกละเอียด `2026-12-18_ai_gazebo_pipeline.md` (ขั้นตอน, การตัดสินใจ, ปัญหาระหว่างทาง)
ร่าง abstract ที่ใช้ผลนี้: `2026-12-19_ispair_abstract_draft.md`

## 1. วัตถุประสงค์
- ตรวจว่า pipeline AI ทั้งวงจร (Depth → terrain features → policy → locomotion → reward/log) ทำงานได้ใน sim ก่อนทดลองหุ่นจริง
- ตอบคำถามผู้ใช้: **บนเส้นทางที่พื้นเปลี่ยนต่อเนื่อง AI เฉลี่ยแล้วดีกว่า Gait ตายตัวหรือไม่** (ไม่จำเป็นต้องดีกว่าทุกพื้น)

## 2. การตั้งค่า
| หัวข้อ | ค่า |
|---|---|
| Simulator | ROS 2 Jazzy + Gazebo Harmonic, โหมด `real_constraints` (4.4 kg, ลำตัว ≥ 85 mm, ยกเท้า ≤ 35 mm, 50 Hz, slew 3.3 rad/s) |
| Context (4 ค่า) | slope pitch, \|slope roll\|, roughness, max step จาก RANSAC plane fit บน point cloud แบบ D435i (ยังไม่ใช้ CNN) |
| Action | Gait (Tripod/Ripple/Wave), ลำตัว 85–135 mm, ยกเท้า 15–35 mm, ความเร็ว 30–100% |
| Reward v2 | ¼·(v/0.10 + NESM_p5/0.04 − slip_per_m/0.40 − CoT/2.0), ถ่วงเท่ากัน; ล้ม = −2.0 |
| โมเดล | Contextual bandit แบบ kernel regression (Nadaraya–Watson, h_c 0.15, h_a 0.3), เลือก action จาก mean − 1·std; temperature 0.02 |
| Safety filter | สลับ Gait เมื่อความมั่นใจ ≥ 0.7, dwell 1.9 s |
| กฎ runner | stall > 15 s = ไม่ผ่าน; ข้ามมุมทางลาดที่สูงกว่าถ้ามุมต่ำกว่าไม่ผ่านทุกครั้ง; ยืนบนทางลาดไม่ได้ = ข้าม |

## 3. ข้อมูลฝึก (`results/ai_collect`, 362 trial, ใช้ฝึก 351)
- พื้นราบ μ 0.5/0.8/1.0; ทางลาดขาขึ้น 15/30/45/50° × μ 0.5/0.8/1.0 และ 35/40° × μ 0.8/1.0; พื้นขรุขระบล็อกสุ่ม 10–30 mm (5 รูปแบบ)
- action แบบ LHS 10 ต่อพื้น + กริดท่า (พื้นราบ, ทางลาด, ขรุขระ) + ทำซ้ำพื้นราบ 5 ครั้ง
- ข้อค้นพบหลัก:
  - **ขีดจำกัดทางลาดเท่ากันทุก Gait** และกำหนดโดยความเสียดทาน: μ 0.5 ≤ 15° (30° ไม่ผ่าน), μ 0.8 ≤ 35°, μ 1.0 ≤ 40° (ตรงกับ S2)
  - **พื้นราบ: Tripod ลำตัว 85 mm ยกเท้า 20 mm @100% ดีที่สุด** (0.198 ± 0.007 vs Tripod 110 0.180, p = 0.006; vs Ripple 85, p = 0.0001) – ตรงกับสมมติฐานผู้ใช้
  - ทางลาด 30–40°: Ripple ดีที่สุด; Wave ไถลน้อยสุด (~0.7 mm/stance) แต่ช้า; Tripod ไถล 2.6–4.3 mm
  - พื้นขรุขระ: Tripod ดีที่สุด, Wave แทบเดินไม่ได้ (stall)
- โมเดลสุดท้าย (`results/ai_model`): leave-one-terrain-out เลือก Gait ตรงกับ Gait ที่ดีที่สุดในข้อมูล **83% ของ 18 พื้น** (RMSE 0.33, R² 0.31); พื้นราบ → Tripod 95/20 @100%, ทางลาด 15–40° → Ripple 105 mm, ขรุขระ → Tripod ลำตัว/ยกเท้าสูง
- โมเดลที่ลองแล้วไม่ใช้: quadratic ridge (เลือกกลับด้านกับข้อมูล, LOTO 13–27%), โมเดลเน้น SSM, kernel ชุด 297 trial (LOTO 73%)

## 4. ประเมินบนพื้นเดี่ยว (`results/ai_eval`, 75 trial, n 3, พื้นที่ไม่อยู่ในชุดฝึก)
| พื้น | AI | Rule | Tripod | Ripple | Wave |
|---|---:|---:|---:|---:|---:|
| พื้นราบ μ 0.6 | +0.219 | **+0.222** | +0.215 | +0.195 | +0.105 |
| ทางลาด 12°/μ 0.6 | +0.152 | +0.156 | +0.146 | **+0.160** | +0.077 |
| ทางลาด 22°/μ 0.9 | +0.043 | −0.050 | +0.061 | **+0.066** | −0.032 |
| ทางลาด 32°/μ 0.9 | −0.026 | −0.121 | −0.053 | **−0.020** | −0.097 |
| ขรุขระ 10–30 mm | −0.196 | −0.172 | **−0.127** | −0.354 | −0.939 |
- โมเดลชุด 297 trial; AI เลือก Gait ถูก 4/5 พื้น, ชนะ rule-based บนทางลาด 22°/32° (p < 0.01), ไม่ต่างจาก Gait ตายตัวที่ดีที่สุดอย่างมีนัยสำคัญ; จุดอ่อน = ท่า (ลำตัวสูงไปบนทางลาด) → แก้ด้วยข้อมูลเพิ่ม 54 trial ก่อนข้อ 5

## 5. เส้นทางพื้นหลากหลายต่อกัน (`results/ai_course`, 50 trial)
- **เกณฑ์กำหนดก่อนรัน**: reward เฉลี่ยของ AI สูงกว่า Gait ตายตัวที่ดีที่สุดของเส้นทาง, Welch t-test p < 0.05; 5 policy × 2 เส้นทาง × n 5; ท่า Gait ตายตัว 100/20 mm @100%
- เส้นทาง (พื้นขรุขระเป็นรูปแบบที่ไม่อยู่ในชุดฝึก):
  - A: ราบ 0.5 m → ขรุขระ 0.6 m → ราบ 0.5 m → ลาด 12° → ลาด 28° 0.7 m (2.21 m)
  - B: ลาด 20° 0.6 m → ลาด 10° → ราบ 1.0 m → ขรุขระ 0.6 m → ราบ 0.5 m (2.91 m)

| เส้นทาง | AI | Rule | Tripod | Ripple | Wave |
|---|---|---|---|---|---|
| A | **−0.590 ± 0.10** (ผ่าน 5/5) | −0.879 (0/5) | −0.928 (0/5) | −0.635 ± 0.12 (5/5) | −0.730 (0/5) |
| B | **−0.337 ± 0.09** (ผ่าน 5/5) | −1.036 (3/5, ล้ม 1) | −0.757 (2/5) | −0.427 ± 0.03 (5/5) | −0.790 (0/5) |

- AI สลับ Gait ระหว่างเดินทุก trial (A: Tripod → Ripple ก่อนทางลาด; B: Ripple บนทางลาด → Tripod บนพื้นราบ)
- **เกณฑ์ล่วงหน้า: ไม่ผ่าน** – Gait ตายตัวที่ดีที่สุดคือ Ripple; ส่วนต่าง A +0.045 (p = 0.54), B +0.090 (p = 0.079)
- AI ดีกว่า rule-based, Tripod และ Wave อย่างมีนัยสำคัญทั้งสองเส้นทาง (p 0.002–0.048)
- ความเร็ว AI vs Ripple: A 49 vs 43 mm/s, B 64 vs 44 mm/s

## 6. ข้อสรุป
1. Pipeline ทำงานครบวงจรใน sim: perception → bandit → locomotion → reward, inference ~5 ms
2. บนทางลาด ความเสียดทาน (ไม่ใช่ Gait) กำหนดมุมสูงสุด; Gait ต่างกันที่ margin, การไถล และความเร็ว
3. AI เรียนรู้ทางเลือกที่สอดคล้องกับข้อมูล: พื้นราบ Tripod เร็ว ลำตัวต่ำ; ทางลาดชัน Ripple; ขรุขระ Tripod ท่าสูง
4. บนเส้นทางพื้นต่อกัน AI ผ่านครบ 10/10 คะแนนเฉลี่ยสูงสุดทั้งสองเส้นทาง และดีกว่า rule-based / Tripod / Wave อย่างมีนัยสำคัญ **แต่ยังไม่ดีกว่า Ripple ตายตัวอย่างมีนัยสำคัญที่ n 5**
- ข้อความที่ใช้ได้: "AI matches or exceeds the best fixed gait on mixed terrain in simulation"; ห้ามเขียนว่า AI ดีกว่าทุก Gait ตายตัวอย่างมีนัยสำคัญ

## 7. ข้อจำกัด
- ข้อมูลฝึกมาจาก sim (ตามข้อตกลง sim ใช้ตรวจ pipeline; ชุดฝึกหลักยังเป็นหุ่นจริง); rigid contact, μ กำหนดเอง, τ servo สมมติ
- ยังไม่ใช้ CNN; กล้องมองไม่เห็น μ (พื้น μ ต่างกันได้ context เท่ากัน)
- Planner แบบ blind: ข้ามยอดทางลาดชัน ≥ 25° ไปพื้นราบไม่ได้ทุก Gait และข้ามสิ่งกีดขวาง > 10 mm ไม่ได้ → เส้นทาง A เปลี่ยนให้จบบนทางลาด
- n 5 ต่อเงื่อนไข, เส้นทางละ 1 รูปแบบพื้นขรุขระ

## 8. งานต่อไปที่เสนอ
- ทดลองยืนยัน AI vs Ripple ตายตัว บนเส้นทางใหม่ที่กำหนดล่วงหน้า n 10 (~40 trial) ถ้าต้องการข้ออ้าง "ดีกว่าทุก Gait"
- เพิ่ม CNN จาก depth; foothold adaptation (Limit Switch/height map); เก็บข้อมูลและประเมินบนหุ่นจริง (H-series)

## 9. ไฟล์
| ไฟล์ | เนื้อหา |
|---|---|
| `ros2_ws/src/hexapod_evaluation/config/ai_collect.yaml`, `ai_eval.yaml`, `ai_course.yaml` | แผนเก็บข้อมูล / ประเมิน / เส้นทาง |
| `ros2_ws/src/hexapod_gait_selector/hexapod_gait_selector/{bandit,reward,action_space}.py` | โมเดล, reward v2, action space |
| `ros2_ws/src/hexapod_evaluation/hexapod_evaluation/{ai_plan,ai_train,ai_rescore,scenario,metrics,e2_runner}.py` | แผน, ฝึก, คำนวณ NESM ย้อนหลัง, พื้น/เส้นทาง, ตัวชี้วัด, runner |
| `ros2_ws/results/ai_collect`, `ai_model`, `ai_eval`, `ai_course` | ข้อมูลฝึก, โมเดลสุดท้าย, ผลประเมินพื้นเดี่ยว, ผลเส้นทาง |
| `ros2_ws/results/ai_eval_v1`, `ai_model_*` อื่น, `ai_eval_ssm`, `ai_course_check` | รอบเก่า / โมเดลที่ไม่ใช้ / check run (เก็บไว้อ้างอิง) |

คำสั่งทำซ้ำ (จาก `ros2_ws`):
```bash
bash scripts/run_e2.sh --real --ai --headless --plan ai_collect -- --config $PWD/src/hexapod_evaluation/config/ai_collect.yaml --resume
PYTHONPATH=src/hexapod_evaluation:src/hexapod_gait_selector python3 -m hexapod_evaluation.ai_rescore --data results/ai_collect
ros2 run hexapod_evaluation ai_train --data results/ai_collect --out results/ai_model
bash scripts/run_e2.sh --real --ai --headless --plan ai_course -- --config $PWD/src/hexapod_evaluation/config/ai_course.yaml --model $PWD/results/ai_model/bandit.npz --resume
```
