# แนวทางแก้ extended abstract IS-PAIR 2027 จากผลจำลองชุด S (16 ธ.ค. 2569)

สถานะ: **ข้อเสนอ** — ยังไม่ได้แก้ตัว abstract (ร่างเดิม: `IS-PAIR2027_Abstract_Hexapod_Adaptive_Gait_preview.pdf` อยู่นอก repo)
ผลที่อ้างอิง: `2026-12-15_ispair_sim_s_series.md` (หัวข้อ "ผล"), `ros2_ws/results/{s2_ramp_ladder,s1_flat,s6_obstacle}/e2_summary.md`

## ข้อกำหนดการส่ง
- ส่งภายใน **20 ธ.ค. 2569 23:59 (UTC+7)**; ≥ 500 คำ; รูปหรือตาราง 1 อัน
- ประกาศผล 15 ม.ค. 2570; camera-ready 30 ม.ค. 2570; งาน 11–12 ก.พ. 2570 ที่ VISTEC
- ใช้**เฉพาะผลจำลอง** (ข้อตกลงผู้ใช้ 15 ธ.ค.)

## 1. ประเด็นหลัก (เปลี่ยนจากแผนเดิม)
แผนเดิม: "ไม่มี Gait ใดดีที่สุดทุกพื้น" แสดงด้วยแผนที่ μ × ความลาด → **ผลไม่สนับสนุน** เพราะทั้ง 3 Gait ขึ้นได้ถึงมุมเดียวกันทุก μ

ประเด็นใหม่ที่ผลรองรับ:
> ภายใต้ข้อจำกัดของหุ่นจริง มุมชันสุดที่ขึ้นได้ถูกกำหนดด้วยความเสียดทาน (ต่ำกว่า atan μ หนึ่งขั้น, เท่ากันทุก Gait) — แต่ Gait ต่างกันชัดที่ **stability margin, การไถล และความเร็ว** ดังนั้นการเลือก Gait แบบปรับตัวควรเลือกจาก margin/ประสิทธิภาพ ไม่ใช่จาก "ขึ้นได้หรือไม่" อย่างเดียว และต้องรู้ μ ของพื้นเพื่อรู้ขอบเขตที่ปลอดภัย

ข้อความสนับสนุน (ตัวเลขใช้ได้ตรง ๆ):
1. ทางลาด μ 0.5 / 0.8 / 1.0: ทุก Gait ขึ้นได้ 25° / 35° / 40° และล้มเหลวที่ 30° / 40° / 45° (atan μ = 26.6° / 38.7° / 45.0°) — ล้มเหลวด้วยการไถลลง ไม่ใช่พลิกคว่ำ
2. SSM min ลดเชิงเส้น ~2.0–2.3 mm ต่อองศา ไม่ขึ้นกับ μ; แนวโน้มถึงศูนย์ที่ 52–55° → พลิกคว่ำเกิดหลังการไถลมาก
3. Wave มี SSM มากกว่า Tripod 8–10 mm ทุกมุม (40°, μ 1.0: 33.4 / 28.2 / 25.6 mm สำหรับ Wave / Ripple / Tripod)
4. ใกล้ขีดจำกัด Tripod ไถล ~1.25 mm ต่อ stance (Ripple/Wave 0.5–0.8 mm) และความเร็วเหลือ 93–94% ของคำสั่ง
5. พื้นราบ: Tripod เร็วสุด 102.8 mm/s (≈ 4 เท่า Wave 26.2 mm/s), Ripple 59.9 mm/s; 15/15 สำเร็จ ไม่ล้ม
6. สิ่งกีดขวาง (เดินแบบไม่รับรู้พื้น): ข้ามได้แค่ ≤ 10 mm แม้ยกลำตัว 135 mm + ยกเท้า 35 mm → แรงจูงใจของ foothold adaptation (Limit Switch / Depth) ในงานต่อไป

## 2. สิ่งที่ต้องแก้ในร่างเดิม
| จุด | ร่างเดิม | แก้เป็น |
|---|---|---|
| มวล | "estimated mass 4.15 kg" | **4.4 kg (weighed)** |
| Limit Switch | อ้างว่ามีที่ปลายขาทุกข้าง | ยังไม่ติดตั้ง → ย้ายไป future work (foothold adaptation) |
| ผล E1–E5 (395 trials, Table 1: 90.0 / 58.1 / 26.3 mm/s, obstacle ที่ลำตัว 135 / ยก 50 mm) | เป็นผลหลัก | ใช้ผลชุด S เป็นหลัก (ข้อจำกัดหุ่นจริง); E1–E5 ถ้าจะเอ่ยถึงให้ระบุว่าเป็น baseline ที่ไม่มีข้อจำกัด (มวล 4.147 kg, ข้อต่อ ±90°, ยกเท้า 50 mm) อย่างมากหนึ่งประโยค — ห้ามนำตัวเลขสองชุดมาเทียบกันในตารางเดียว |
| Table 1 | ตาราง E2 | แทนด้วยรูป `s2_slope_margin` (รูปเดียวพอตามข้อกำหนด) หรือถ้าเลือกตาราง ใช้ตารางสรุปข้อ 5 |
| AI / decision layer (CNN + RL) | ถ้าเขียนเป็นผลงาน | เขียนเป็น **future work / ระบบที่กำลังพัฒนา** — ยังไม่มีผล |
| อีเมลอาจารย์ | `[advisor email]` | ใส่อีเมลจริงก่อนส่ง |

## 3. โครงสร้างและงบคำ (~550–650 คำ)
| ส่วน | คำ | เนื้อหา |
|---|---:|---|
| Title | – | เสนอ: "Insect-Inspired Gait Selection for a Hexapod Robot: Friction-Limited Slope Climbing and Gait-Dependent Stability Margins in Simulation" (หรือคงชื่อเดิม แต่ตัด "adaptive" ออกจากผลถ้าไม่มี decision layer) |
| Introduction | 100–120 | การเดินบนพื้นหลากหลาย; Tripod/Ripple/Wave trade-off ความเร็ว–เสถียรภาพ; คำถาม: Gait ใดเหมาะกับลาด/ความเสียดทานใด ภายใต้ข้อจำกัดหุ่นจริง |
| System | 100–120 | 18 DOF, TD-8135MG, RPi 5, D435i, IMU; 4.4 kg; gait generator + analytic IK; posture control |
| Simulation method | 120–150 | ROS 2 Jazzy + Gazebo Harmonic (DART); ข้อจำกัดหุ่นจริง: ช่วงข้อต่อจาก calibration, ลำตัว ≥ 85 mm, ยกเท้า ≤ 35 mm, 50 Hz, slew 3.3 rad/s + หน่วง 20 ms; ladder ทางลาด 0–60° ทีละ 5° × μ {0.5, 0.8, 1.0}, n = 3, ผ่าน 2/3, 25 mm/s; ตัวชี้วัด: success, SSM, slip ต่อ stance, ความเร็ว |
| Results | 150–180 | ข้อ 1–6 ข้างบน + อ้างรูป |
| Discussion / Future work | 80–100 | มุมสูงสุดขึ้นกับ μ → ต้องประมาณความเสียดทาน; เลือก Gait จาก margin/ความเร็ว; CNN จาก Depth + RL เลือก Gait/ท่า; Limit Switch สำหรับ foothold; ทดสอบหุ่นจริง (H-series) |

## 4. รูป
- ไฟล์: `ros2_ws/results/figures_ispair/s2_slope_margin.pdf` (vector) / `.png`; สร้างใหม่ด้วย `python3 scripts/make_s_figures.py results/s2_ramp_ladder --out results/figures_ispair` (จาก `ros2_ws`)
- คำบรรยายเสนอ: *"Fig. 1. Simulated ramp climbing under real-robot constraints (4.4 kg, 25 mm/s, posture control on). (a) Minimum static stability margin versus ramp angle for μ = 1.0; dashed lines mark the sliding limit atan μ for the tested friction coefficients; every gait failed at the first 5° step above it. Dotted lines extend the linear SSM trend to zero (tip-over, 52–55°). (b) Mean foot slip per stance phase."*
- ภาพ world `lab_arena_overview.png` **ไม่ใช้** ใน abstract (ไม่มีผลจาก world นี้)

## 5. ข้อจำกัดที่ต้องเขียน (สั้น 1–2 ประโยค)
- τ ของ servo (0.03 s) เป็นค่าสมมติ ยังไม่วัด step response → ความเร็วที่ได้ 103–105% ของคำสั่งขึ้นกับค่านี้
- rigid contact (DART), μ ของพื้นเป็นค่ากำหนด ไม่ได้วัด
- ความละเอียดมุม 5°, n = 3 ต่อมุม → ขีดจำกัดจริงอยู่ในช่วง [มุมที่ผ่าน, มุมที่ล้ม)
- Wave ที่ 45°/μ 1.0 ยืนท่าเริ่มไม่ได้ (นับเป็นไม่ผ่าน) — ไม่ต้องเขียนใน abstract แต่ต้องตอบได้ถ้าถูกถาม
- CoM ยังไม่ได้วัด; การกระจายมวลมาจาก CAD × scale

## 6. ข้อควรระวังในการเขียน
- อย่าเขียนว่า Gait หนึ่ง "ขึ้นลาดได้ชันกว่า" — ผลเท่ากันทุก Gait
- อย่าเขียนว่ามี "real-time adaptive switching" ทำงานแล้ว — ยังไม่มีผลของ decision layer
- อย่าอ้างผลหุ่นจริง (ข้อตกลง: ใช้เฉพาะ sim)
- SSM ในผลสิ่งกีดขวางไม่รายงาน (สูตรอ้างอิงระนาบพื้น; เหมือน E5)
- ระบุ "in simulation" ทุกครั้งที่ให้ตัวเลข

## ขั้นต่อไป
1. ผู้ใช้ยืนยันประเด็นหลัก (ข้อ 1)
2. แก้ abstract ครั้งเดียวตามข้อ 2–6 แล้วนับคำ (≥ 500)
3. ตรวจอีเมล/ชื่อ/สังกัด แล้วส่งก่อน 20 ธ.ค. 23:59

## รูป Fig. 1 (b)–(d) ภาพ Gazebo ใหม่ (17 ธ.ค. 2569)
- สคริปต์ `ros2_ws/scripts/capture_ispair_fig1.py --scene robot|robot_arena|ramp|surfaces` (รันกับ `sim.launch.py ... real_constraints:=true` ที่เปิดอยู่); ผลใน `results/figures_ispair/fig1b_*.png`, `fig1c_*.png`, `fig1d_*.png` (ครอปเป็นสัดส่วนประมาณ 2.38:1 แล้ว) และภาพเต็ม 1920×1080 `fig1_*.png`
- (b) `flat_world`, Wave ท่ายืน 100/20 mm, มุม 3/4 ด้านหน้าขวา เงย 25° ฉากหลังเทาเรียบ (flat_world ไม่มีเงา)
- (c) world ใหม่ `lab_arena_ramp25.sdf` (`make_lab_world.py --ramp-deg 25 --ramp-length 2`: **ทางลาดยาว 2 m ตามแนวลาด**, สูง 0.85 m; แก้ 17 ธ.ค. จาก 1 m), ทางลาดไม้อัด μ 0.5, Wave + posture control, วางบนทางลาดแบบ S2 ที่ 0.25 m ใต้กึ่งกลาง แล้วเดินขึ้นถึงกึ่งกลาง (1 m); ภาพหลักเห็นทางลาดทั้งเส้น, `_alt_closer` / `_alt_close` ซูมเข้า; ถ้าเริ่มจากพื้นราบ เท้าหน้าจะชนตีนทางลาด (planner แบบ blind เหมือน S6)
- (d) หุ่นบนเลนกระเบื้อง กล้องอยู่นอกกำแพงฝั่งใต้ มองลง 35° ให้เห็นปูน/กระเบื้อง/แผ่นโยคะ/ทราย
- ต้อง spawn ใน arena ด้วย `spawn_x:=-3.25 spawn_y:=<lane>`: ค่าเริ่มต้น x = −5.45 อยู่ขอบพื้น หุ่นจะตกจากพื้น แล้ว teleport ทีหลังทำให้ฟิสิกส์พัง (RTF ≈ 0.003)
- สีส้มของหุ่นเปลี่ยนเป็นส้มแบบ Claude #D97757 (`materials.xacro` `petg_orange` = linear 0.694 0.184 0.095 เพราะ Gazebo แปลงสีเป็น sRGB ค่าเดิม 0.95 0.45 0.10 จึงออกเป็นสีเหลือง); สีใน RViz จะเข้มกว่าเดิม
