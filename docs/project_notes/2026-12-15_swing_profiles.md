# เปรียบเทียบรูปแบบ Swing trajectory ใน Gazebo (15 ธ.ค. 2569, เพิ่ม trapezoidal)

สถานะ: **เครื่องมือเปรียบเทียบในการจำลองเท่านั้น** ค่าเริ่มต้นยังเป็น `matched_quintic` (แบบที่ใช้ตั้งแต่ E2) ยังไม่ได้ทดสอบบนหุ่นจริง

อ้างอิงงานวิจัยของแต่ละแบบ: Doc "อ้างอิงรูปแบบการเคลื่อนที่ของขา Hexapod" (Claude Docs, https://claude.ai/artifact/YaSvEZ6TfmYJF2Skb6vyvv)

## รูปแบบที่เพิ่ม (`hexapod_locomotion/trajectory.py`, `SWING_PROFILES`)

ทุกแบบใช้ stance เส้นตรงความเร็วคงที่เหมือนเดิม ต่างกันเฉพาะช่วง swing

| profile | รูปร่างช่วง swing | cycle stretch (`cadence.SWING_PROFILE_SCALE`) |
|---|---|---|
| `matched_quintic` | quintic Hermite ที่ความเร็วปลายเท่ากับ stance + sin² (ค่าเดิม) | ×1.00 |
| `rectangular` | ยกขึ้น → ก้าวไป → วางลง (3 ช่วง smoothstep) | ×2.55 |
| `trapezoidal` | ยก/วางช่วงละ 35% ของ swing (cosine ramp) ขณะก้าวไปด้วย: ด้านเอียง หลังแบน | ×1.50 |
| `sinusoidal` | ครึ่งวงรี x = −0.5cos(πt), z = sin(πt) | ×1.00 |
| `cycloid` | composite cycloid (Sakakibara) ความเร็วและความเร่งปลายเป็นศูนย์ | ×1.30 |
| `bezier` | Bézier อันดับ 8 มี backswing ตอนยกและ retraction ก่อนวาง | ×1.45 |

![foot paths](figures/2026-12-15_swing_profiles.png)

- **Cycle stretch:** ตาราง cadence (`cadence.py`) คำนวณมาจาก `matched_quintic` จึงยืดรอบเดินของแต่ละ profile ด้วยค่าคงที่ข้างบน ให้ความเร็วข้อต่อสูงสุด ≤ 90% ของ 3.65 rad/s ค่ามาจาก sweep ด้วย planner แบบ offline บน URDF จริง ครอบคลุม tripod/ripple/wave, ยกเท้า 20 และ 35 mm, ลำตัว 100 mm และคำสั่งสูงสุด 0.1 m/s / 0.4 rad/s ผลหลังยืด: peak 2.1–3.3 rad/s และ IK ไม่ล้มเหลวทุกกรณี
- **การสลับขณะเดิน (`/swing_profile_command`):** ขาที่ลอยอยู่ใช้รูปร่างเดิมจนวางเท้า และขาจะเริ่มใช้แบบใหม่เมื่ออยู่ใน stance เท่านั้น ส่วน cycle stretch ค่อย ๆ ปรับที่ 0.5 /s เพราะ stride = ความเร็ว × stance time ถ้าเปลี่ยนรอบเดินทันที เป้าหมายเท้าจะกระโดด ทดสอบสลับครบทุกแบบที่ 0.1 m/s บน URDF จริงแล้ว peak ≤ 3.25 rad/s
- **ข้อจำกัด:** แบบอื่นนอกจาก `matched_quintic` ยกและวางเท้าด้วยความเร็วแนวราบเป็นศูนย์ ขณะที่ขา stance ยังเคลื่อนที่อยู่ เท้าจึงลากกับพื้นช่วงสั้น ๆ

## ผลใน Gazebo (flat_world, 15 ธ.ค. 2569)

`scripts/swing_profile_demo.sh`: เดินหน้าตามคำสั่ง แต่ละแบบเดินให้เข้าที่ก่อน (settle) แล้ววัดด้วย ground-truth odom (tripod 5+12 s, ripple 9+14 s, wave 14+20 s) ยกเท้า 20 mm ลำตัว 100 mm วัดรอบเดียวต่อเงื่อนไข ยังไม่ได้ทำซ้ำ

ความเร็วเดินจริงเป็น % ของคำสั่ง:

| profile (ก่อนเพิ่ม trapezoidal) | Tripod (50 mm/s) | Ripple (50 mm/s) | Wave (25 mm/s) |
|---|---|---|---|
| matched_quintic | 90 | 102 | 105 |
| rectangular | 79 | 47 | 41 |
| sinusoidal | 79 | 100 | 105 |
| cycloid | 87 | 92 | 81 |
| bezier | 95 | 83 | 73 |

- ไม่ล้ม ไม่มี IK failure ทุกเงื่อนไข drift ด้านข้าง ≤ 0.1 mm/s และ tilt สูงสุด ≤ 0.7°
- rectangular ช้าลงมากใน Ripple/Wave เพราะรอบเดินยืด ×2.55 ทำให้ stride ที่ต้องใช้เกิน `max_stride` 50 mm จึงถูกจำกัด (เช่น Ripple: stance 2.2 s → ได้สูงสุด ~23 mm/s) ข้อนี้คือราคาของการยกเท้าแบบกล่องภายใต้ขีดจำกัดความเร็ว servo
- ยังไม่ได้วัดบนพื้นขรุขระหรือสิ่งกีดขวาง (obstacle_course) ซึ่งเป็นจุดที่ rectangular และ Bézier น่าจะได้เปรียบ

## Trapezoidal เทียบ Rectangular: ความเร็วสูงสุด (Gazebo, 15 ธ.ค. 2569)

- ที่มา: rectangular ได้แค่ ~30 mm/s (Tripod ยกเท้า 35 mm) เพราะรอบเดินยืด 2 ชั้นคูณกัน: ×1.36 (cadence ยกเท้า 35 mm) × ×2.55 (รูปร่าง) → รอบ 3.28 s, stance 1.64 s, stride จำกัด 50 mm → 30.5 mm/s
- ออกแบบ trapezoidal ด้วย sweep offline บน URDF จริง (ความเร็วข้อต่อสูงสุด/รูปร่าง): ตัวจำกัดคือ**ความเร็วแนวดิ่ง**ตอนยกและวาง ไม่ใช่แนวราบ
  - smoothstep ยก 25% + ก้าวช่วง 10–90% ต้องยืด ×2.51; ยก 30% ×2.08–2.11; ยก 35% (smoothstep) ×1.79
  - **cosine ยก 35% + ก้าวตลอด swing: ×1.48 (เลือก, ปัดเป็น 1.50)**, ระหว่างยกเท้าเคลื่อนไปหน้า 24% ของ stride; cosine ยก 40% ×1.27 (32%), ยก 45% ×1.11 (41%) ด้านเอียงขึ้นจนใกล้ cycloid
- วัด: คำสั่ง 100 mm/s (เกินเพดานทุกแบบ = วัดความเร็วสูงสุด), flat_world, ลำตัว 100 mm, 2 รอบต่อเงื่อนไข (ได้ค่าตรงกันทั้งสองรอบ ต่างกัน ≤ 0.3 mm/s), settle/measure tripod 8/12 s, ripple 12/15 s, wave 20/25 s

ความเร็วสูงสุดที่วัดได้ (mm/s):

| Gait | ยกเท้า | matched_quintic | rectangular | trapezoidal | trapezoidal / rectangular |
|---|---|---|---|---|---|
| Tripod | 20 mm | 90.0 | 39.9 | 62.7 | ×1.57 |
| Tripod | 35 mm | 74.2 | 29.8 | 48.4 | ×1.62 |
| Ripple | 20 mm | 58.9 | 23.7 | 40.0 | ×1.69 |
| Ripple | 35 mm | 42.4 | 16.8 | 28.4 | ×1.69 |
| Wave | 20 mm | 26.3 | 10.3 | 17.6 | ×1.71 |
| Wave | 35 mm | 17.6 | 6.9 | 11.7 | ×1.70 |

- ไม่ล้ม ไม่มี IK failure, drift ≤ 0.3 mm/s, tilt ≤ 0.5°; ความเร็วข้อต่อสูงสุดจาก planner ≤ 3.20 rad/s (≤ 88% ของ 3.65)
- trapezoidal เร็วกว่า rectangular 57–71% แต่ยังช้ากว่า matched_quintic ประมาณ 1/3 (ราคาของการยกเท้าใกล้แนวดิ่งใกล้จุดวางเท้า)
- ยังไม่ได้วัดข้อได้เปรียบเรื่องข้ามสิ่งกีดขวาง (obstacle_course / E5) ซึ่งเป็นเหตุผลที่จะเลือก rectangular/trapezoidal

## วิธีใช้

```bash
# เปิดแบบเดียว
ros2 launch hexapod_bringup sim.launch.py world:=flat_world.sdf swing_profile:=cycloid
# สลับขณะเดิน: teleop_keyboard กด p หรือ
ros2 topic pub --once /swing_profile_command std_msgs/String "data: bezier"
# เดโมอัตโนมัติ + ตารางผล
scripts/swing_profile_demo.sh --gait tripod            # --keep เปิดค้างไว้ขับเอง
scripts/swing_profile_demo.sh --gait tripod -- --speed 0.1 --profiles matched_quintic rectangular trapezoidal --steps 0.02 0.035 --repeat 2
scripts/swing_profile_demo.sh --gait wave -- --speed 0.025 --settle 14 --measure 20
```
