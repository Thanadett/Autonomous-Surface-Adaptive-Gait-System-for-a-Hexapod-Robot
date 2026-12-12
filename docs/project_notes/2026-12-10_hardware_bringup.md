# ฮาร์ดแวร์ชุดปัจจุบันและขั้นแรกของหุ่นจริง: manual control (10 ธ.ค. 2569)

สถานะ (อัปเดต 12 ธ.ค. 2569): calibrate ครบ 18 ข้อต่อแล้ว และ**ผู้ใช้ยืนยันว่า stack ใช้งานได้บนหุ่นจริง**
ด้วย teleop คีย์บอร์ด (ดูหัวข้อ "ผลบนหุ่นจริง (11–12 ธ.ค.)")
โค้ดอยู่บน branch `p6-manual-hardware` (commit แรก `f696e27`; calibration + ข้อจำกัดระยะ `39a8e36`; ปุ่มเปลี่ยน gait บนคีย์บอร์ด `5657221`)
เป้าหมายของขั้นนี้คือให้หุ่นยืนและเดินได้ด้วยการควบคุมแบบ manual ก่อน แล้วจึงทำ P2 (perception) และการเลือก Gait อัตโนมัติ

## ฮาร์ดแวร์ที่ใช้ (ผู้ใช้ยืนยัน 10 ธ.ค. 2569; แทนค่าใน `2026-09-25_urdf_parameters.md`)
| หัวข้อ | ปัจจุบัน | เดิม (25 ก.ย.) |
|---|---|---|
| บอร์ดขับเซอร์โว | บอร์ด servo 24 ช่อง V3.0 (มีช่อง PS-2) ผ่าน USB-UART, 115200 baud, คำสั่ง `#<ch>P<us>…T<ms>\r\n`, **open loop ไม่มี feedback ตำแหน่ง** | PCA9685 × 2 ผ่าน I2C |
| เซอร์โว | TD-8135MG 180° × 18 ที่ 6.0 V (ไม่เปลี่ยน) | – |
| IMU | ICM20948 + LPS22HB (10-DOF) อ่านผ่าน Pico 2W ทาง USB → Madgwick → `/imu/data` | BNO055 |
| คอมพิวเตอร์ | ช่วงทดลองแรกใช้**โน้ตบุ๊ก** (Ubuntu 24.04 + Jazzy) ต่อบอร์ดผ่าน USB; ภายหลังย้ายไป RPi 5 (ใช้ stack เดิมได้ทันที) | RPi 5 |
| การควบคุม | คีย์บอร์ด (ค่าเริ่มต้นตั้งแต่ 11 ธ.ค.) หรือจอย Xbox ผ่าน `joy` + ROS 2 (`use_joy:=true`) | – |
| Depth camera | D435i มีอยู่แล้ว แต่ยังไม่ได้ต่อเข้า stack | – |
| Limit Switch ปลายขา / e-stop | **ยังไม่ติดตั้ง** | – |

## สเปก TD-8135MG (ค้นจากเว็บ 10 ธ.ค.)
- ไม่มี datasheet จากผู้ผลิตโดยตรง ข้อมูลมาจากหน้าขายสินค้า: Tiankong RC, SharingWin และ Bot'n Roll (แหล่งเดิม)
- 32.7 kg·cm และ 0.32 s/60° ที่ 4.8 V; 35.2 kg·cm และ 0.22 s/60° ที่จุดแรงดันสูง
  - Tiankong ระบุจุดแรงดันสูงเป็น 8.4 V ส่วน SharingWin ระบุ 7.2 V
- กระแส stall 2.6–2.8 A ที่ 4.8 V และ 3.4–3.8 A ที่จุดแรงดันสูง; กระแสตอนไม่มีโหลด 140–200 mA
- พัลส์ 500–2500 µs, จุดกลาง 1500 µs, 180° ±3°, **dead band 5 µs**, หนัก 56 g
- มีขายทั้งรุ่น 180°, 270° และ 360° (หมุนต่อเนื่อง) ต้องตรวจว่าที่ซื้อมาเป็น 180°
- ค่าในโมเดลยังเป็นค่าเดิม: 3.29 N·m และ 3.65 rad/s ที่ 6.0 V ประมาณเชิงเส้นจาก 4.8/8.4 V
  - ถ้าจุดแรงดันสูงจริงคือ 7.2 V ค่าจริงที่ 6 V จะสูงกว่านี้เล็กน้อย โมเดลจึงอยู่ฝั่งระมัดระวัง
  - ยังต้องวัดจริงบนโต๊ะทดลอง
- กระแสรวมกรณีเลวร้ายที่ 6 V ประมาณ 3.2 A × 18 ≈ 58 A ต้องออกแบบ regulator และสายไฟให้รับพีคได้

## ซอฟต์แวร์ที่เพิ่ม
| ส่วน | ไฟล์ | หมายเหตุ |
|---|---|---|
| ros2_control plugin | `hexapod_hardware/src/hexapod_system.cpp` (`hexapod_hardware/HexapodSystem`) | มี interface เหมือน GazeboSimSystem → `locomotion_node` และ JTC ใช้ได้โดยไม่ต้องแก้ |
| การแปลงมุมเป็นพัลส์ | `hexapod_hardware/src/servo_mapping.cpp` | `us = center_us + direction × q × 2000/π`; จำกัดตาม joint limit และ `[min_us, max_us]` |
| เครื่องมือ calibrate | `hexapod_hardware/scripts/servo_calibrate.py` | บันทึก `channel`, `center_us` (ท่าศูนย์ URDF), `direction`, `min/max_us` ลง `config/calibration.yaml` |
| IMU node | `hexapod_hardware/scripts/pico_imu_node.py` | คัดลอกจาก `pico_imu_test/` |
| Teleop (จอย) | `hexapod_locomotion/teleop_joy.py` | ต้องกด LB ค้าง (deadman) ถึงจะขยับ; เปิดด้วย `use_joy:=true` |
| Teleop (คีย์บอร์ด) | `hexapod_locomotion/teleop_keyboard.py` | ค่าเริ่มต้น; รันใน terminal แยก (launch ไม่ได้เปิดให้); ปุ่มเดิน latch จนกด space; `x` ออกพร้อมส่งคำสั่งหยุด |
| Launch | `hexapod_bringup/launch/real.launch.py`, `config/controllers_real.yaml` | 50 Hz; `use_imu`, `use_rviz`, `max_velocity`, `servo_port`, `use_joy` (ค่าเริ่มต้น false) |
| URDF | `use_hardware:=true` ใน `hexapod.urdf.xacro` | sim และ mock ไม่เปลี่ยน |

**ปุ่มจอย:**

| ปุ่ม | หน้าที่ |
|---|---|
| LB (กดค้าง) | deadman |
| ก้านซ้าย | เดินหน้า/ถอย และเดินข้าง |
| ก้านขวา | หมุนตัว |
| D-pad ซ้าย/ขวา | ความเร็ว (เริ่ม 30%) |
| D-pad ขึ้น/ลง | ความสูงลำตัว |
| RB | สลับ tripod → ripple → wave |
| A/B/X | gesture |

**ปุ่มคีย์บอร์ด** (`ros2 run hexapod_locomotion teleop_keyboard --ros-args -p min_stance_height_m:=0.085 -p speed_fraction:=0.3`):

| ปุ่ม | หน้าที่ |
|---|---|
| w / s | เดินหน้า / ถอย (ค้างจนกด space) |
| a / d | เดินข้างซ้าย / ขวา |
| q / e | หมุนซ้าย / ขวา |
| space | หยุด |
| + / - | ความเร็ว 10–100% (เริ่มตาม `speed_fraction`) |
| r / f | ความสูงลำตัว ขึ้น / ลง |
| 1 / 2 / 3 | gesture bow / wave / sway |
| g | สลับ tripod → ripple → wave (เรียก `/set_gait_mode` เป็น `MANUAL:<gait>`; เริ่มวนจาก `initial_gait`) |
| t | กลับโหมด `AUTO` (ให้ `gait_selector` เลือก) |
| x / Ctrl-C | ออก |

ถ้าไม่ใช้ teleop ก็เปลี่ยน gait ได้ด้วย
`ros2 service call /set_gait_mode hexapod_interfaces/srv/SetGaitMode "{mode: 'MANUAL:ripple'}"`
หรือเลือกตั้งแต่ launch ด้วย `initial_gait:=ripple`
หมายเหตุ: `locomotion_node` เริ่มในโหมด `AUTO` ถ้าไม่มีโหนดใด publish `/gait_selection` จะใช้ `initial_gait`

## ข้อควรระวังด้าน real-time และความปลอดภัย
- **ไม่มี feedback:** `/joint_states` คือมุมที่สั่งไปล่าสุด ไม่ใช่ค่าที่วัดได้
  - E1 และ reward ที่อิง joint state จริงต้องรอ sensor หรือการวัดภายนอก
- **รอบควบคุม 50 Hz:** คำสั่งหนึ่งบรรทัดยาวสุดประมาณ 150 byte ใช้เวลาประมาณ 13 ms ที่ 115200 baud
  - ส่งเฉพาะช่องที่ค่าเปลี่ยนพร้อม `T20`
- **จำกัดความเร็วข้อต่อ:** ค่าเริ่มต้น 2.0 rad/s (`max_velocity`)
  - ท่าเดินที่ความเร็วสูงสุดต้องการถึงประมาณ 3.3 rad/s ถ้าจำกัดไว้ต่ำ หุ่นจะเดินตามคำสั่งไม่ทัน
  - ช่วงแรกจึงเดินที่ประมาณ 30% ของความเร็วสูงสุด
- **ตอนเริ่มทำงาน:** ระบบสั่งไปท่าศูนย์ URDF ด้วย `T2000` และไม่รับคำสั่งอื่นใน 2 วินาทีนั้น
  - บอร์ดไม่รู้ตำแหน่งของ servo หลังเปิดไฟ คำสั่งแรกจึงอาจยังเร็ว
  - ต้องวางหุ่นบนแท่นและจัดขาให้ใกล้ท่าศูนย์ก่อนเปิดไฟ servo
- **e-stop:** ตอนนี้มีทางเดียวคือตัดไฟ servo เมื่อคำสั่งหยุด บอร์ดจะค้างพัลส์ล่าสุดไว้ (servo ไม่ปล่อยตัวอ่อน)
- **calibration ไม่ครบ:** plugin ไม่ยอมเริ่มทำงานจนกว่าจะ calibrate ครบทั้ง 18 ข้อต่อ
- **`front_right_tibia_link`:** เฟรมหมุน 180° รอบแกน X ต้องตรวจทิศหมุนของข้อนี้ให้ดี

## ผลการทดสอบ (10 ธ.ค.)
- `colcon test` ทั้ง workspace ผ่าน 103/103
  - รวม gtest ของ servo mapping 6 ตัว และ test ของ teleop_joy 4 ตัว
- `sim_smoke_test.sh` ผ่าน 22 / เตือน 0 / ไม่ผ่าน 0
- รัน `real.launch.py` กับ serial จำลอง:
  - plugin โหลดได้
  - บรรทัดแรกที่ส่งคือ `#1P1500…#18P1500T2000`
  - การจำกัดความเร็วทำงาน (25 µs ต่อรอบ = 2 rad/s)
  - เมื่อสั่ง `/cmd_vel` มีคำสั่งท่าเดินส่งออกไป
- ยังไม่ได้ทดสอบกับบอร์ดจริง, servo จริง และจอยจริง (ดูผลบนหุ่นจริงด้านล่าง)

## ผลบนหุ่นจริง (11–12 ธ.ค.)
- **calibration (11 ธ.ค.):** ครบ 18 ข้อต่อใน `hexapod_hardware/config/calibration.yaml` จาก `servo_calibrate.py`
- **ข้อจำกัดระยะของ femur:** femur ชนเฟรมที่ +75° (ยกเข่าขึ้น) จึงจำกัดใน calibration ไว้ที่ +70°
  - ด้วยตำแหน่งเท้าของ planner ถ้าลำตัวต่ำกว่าประมาณ 85 mm หรือยกเท้าสูงกว่าประมาณ 35 mm femur จะต้องเกินมุมนี้
    (80 mm / ยก 20 mm → 70°, 70 mm → 82°, 100 mm / ยก 50 mm → 79°) แล้ว plugin จะ clamp ทำให้เท้าไม่ตามแผน
  - `real.launch.py` จึงตั้ง `min_stance_height_m = 0.085` และ `max_step_height_m = 0.035` (femur ≤ ประมาณ 65°)
  - ใช้กับหุ่นจริงเท่านั้น การจำลองและ `gait.yaml` ยังใช้ 70–135 mm
- **teleop คีย์บอร์ดเป็นค่าเริ่มต้น** (`use_joy` = false) และเพิ่มปุ่ม `g` / `t` สำหรับเปลี่ยน gait (12 ธ.ค.)
  - ทดสอบปุ่ม `g`/`t` กับ service จำลองแล้ว ได้ `MANUAL:ripple → MANUAL:wave → MANUAL:tripod → AUTO` ตามลำดับ
- **ผู้ใช้ยืนยัน 12 ธ.ค. ว่าใช้งานได้บนหุ่นจริง** (ยังไม่ได้บันทึกผลเชิงปริมาณ เช่น ความเร็วเดินจริง หรือผลแต่ละ gait บนพื้น)
- **ปัญหาที่พบ: บอร์ด servo หลุดจาก USB (12 ธ.ค. 15:20)**
  - อาการ: ประมาณ 12 s หลัง `HexapodSystem` activate ได้ `serial write: Input/output error`
    แล้ว controller_manager ปิด hardware และ controller ทั้งหมด
  - kernel log: `USB disconnect` เวลาเดียวกัน บอร์ดต่อกลับเองเป็น `ttyACM1` (เพราะ `ttyACM0` ยังถูกเปิดค้าง)
    และก่อน launch มี `device descriptor read/64, error -110` หลายครั้ง แปลว่าการเชื่อมต่อ USB ไม่เสถียรอยู่แล้ว
  - สาเหตุที่เป็นไปได้: ไฟเลี้ยงบอร์ดตกตอน servo รับโหลด, สาย/พอร์ต USB, หรือกราวด์ **ยังไม่ได้ยืนยันสาเหตุ**
  - plugin ไม่ต่อใหม่เองหลัง error ซึ่งถือว่าปลอดภัยสำหรับระบบ open loop
  - ทางแก้ชั่วคราว: ระบุพอร์ตแบบ by-id ซึ่งไม่เปลี่ยนตามลำดับการต่อ
    `servo_port:=/dev/serial/by-id/usb-RTrobot_RTrobot_Servo_Controller_6C6A52B70331-if00`
    (บอร์ดแสดงตัวเป็น USB CDC `0415:0115` "RTrobot Servo Controller" จึงได้ชื่อ `ttyACM*` ไม่ใช่ `ttyUSB*`)

## ขั้นต่อไป
1. เตรียมไฟเลี้ยง servo 6 V แยก ต่อกราวด์ร่วม และวางสวิตช์ตัดไฟให้เอื้อมถึง
2. ~~ทดสอบบอร์ดทีละช่องด้วย `servo_calibrate.py` (หุ่นอยู่บนแท่น)~~ (calibrate แล้ว 11 ธ.ค.)
   - ตรวจว่าบอร์ดใช้เลขช่องเริ่มที่ 0 หรือ 1
   - ตรวจว่าบอร์ดมีคำสั่ง release หรือไม่
3. ~~calibrate ครบ 18 ข้อต่อ~~ (เสร็จ 11 ธ.ค.) แล้วเทียบท่าหุ่นจริงกับ RViz
   - ผลนี้ตอบ TODO ข้อ 4 ใน `2026-09-25_urdf_parameters.md` เรื่องความสัมพันธ์ระหว่าง neutral ของ servo กับท่าศูนย์ URDF
4. รัน `ros2 launch hexapod_bringup real.launch.py use_rviz:=true` บนแท่น แล้วค่อยลงพื้น
   - เริ่มจาก tripod ที่ 30% แล้วค่อยลอง ripple และ wave
5. ทำ udev rule ให้ชื่อพอร์ตของบอร์ดและ Pico คงที่ (ระหว่างนี้ใช้ `/dev/serial/by-id/...`)
   - หาสาเหตุที่บอร์ดหลุดจาก USB: ตรวจไฟเลี้ยงฝั่ง logic ของบอร์ด, ลองสาย USB สั้นเสียบตรง, ลองเปิดบอร์ดโดยไม่ต่อ servo
6. ภายหลัง:
   - ติดตั้ง Limit Switch และ e-stop
   - ต่อ D435i เข้า stack (P2)
   - วัดแรงบิดและความเร็วของ servo ที่ 6 V
   - แก้ `tools/mass_budget.yaml` ให้ตรงกับบอร์ดและ IMU ชุดใหม่ (เดิมคิดมวลของ PCA9685 และ BNO055)
   - เปลี่ยน noise model ของ IMU ใน Gazebo จาก BNO055 เป็น ICM20948

แหล่งอ้างอิง: [Tiankong RC TD-8135MG](https://www.tiankongrc.com/sale-51835036-tiankongrc-td-8135mg-35kg-360-degree-continuous-rotation-servo-digital-coreless-500-s-2500-s-large-t.html), [SharingWin TD-8135MG](https://sharingwin.com/product/35kg-digital-waterproof-rc-servo-copy/)
