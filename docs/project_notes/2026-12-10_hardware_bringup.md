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
- **จำกัดความเร็วข้อต่อ:** ค่าเริ่มต้น 2.0 rad/s (`max_velocity`) → **เปลี่ยนเป็น 3.3 rad/s ตั้งแต่ 12 ธ.ค.** (ดู "ความเร็วเดินบนหุ่นจริง")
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

## ทดสอบสั่งบอร์ดผ่าน ESP32 แทน USB (12 ธ.ค. 2569)
- เป้าหมาย: แยกว่าบอร์ดหลุดเพราะลิงก์ USB ของบอร์ดเองหรือไม่ จึงต่อโน้ตบุ๊ก --USB--> ESP32 DevKitC --GPIO25 (TX)--> RX (UART/TTL) ของบอร์ด + GND
  - โค้ด firmware และสคริปต์ทดสอบอยู่ใน `esp32_servo_bridge/` ซึ่งส่งต่อทุก byte โดยไม่แก้ และฝั่ง ROS ไม่ต้องแก้
- **ช่อง UART ของบอร์ดตั้งค่าเริ่มต้นไว้ที่ 9600 baud** (USB ใช้ 115200) ยืนยันด้วย `baud_scan.py` และคู่มือ RTrobot
  - เปลี่ยนได้จากโปรแกรม RTrobot: Setting → Hardware → UART Baud Rate (4800, 9600, 19200, 38400, 57600, 115200)
  - ที่ 9600 สั่งทีละข้อด้วย `joint_sweep.py` **ขยับครบ 18 ข้อ** (ผู้ใช้ยืนยัน)
  - ที่ 9600 ส่งได้ประมาณ 960 byte/s แต่ตอนเดิน plugin ส่งได้ถึงประมาณ 7 kB/s ต้องตั้ง UART ของบอร์ดเป็น 115200 ก่อนใช้กับ ROS
  - ESP32 ไม่รีเซ็ตตอนเปิดพอร์ต (ทดสอบเปิด 3 ครั้ง ไม่เห็นข้อความบูต)
- ไฟ CPU ของบอร์ด (จากคู่มือ): ใช้ USB **หรือ** VDD (5–9.6 V) หรือขา VCC บน header UART (5 V เท่านั้น); ห้ามต่อ USB กับ VDD พร้อมกัน
  - LED แดง = ไฟ CPU, LED เขียว = ไฟ servo
- **ตั้ง UART เป็น 115200 ไม่สำเร็จ:** โปรแกรม RTrobot Linux 3.7.8 กด Apply แล้วขึ้น "setting fail" และหลังรีสตาร์ทบอร์ดยังรับที่ 9600
  - คู่มือที่มากับโปรแกรมเขียนสำหรับรุ่น "Async" (ค่าเริ่มต้น 115200) ไม่ใช่รุ่น 24 ช่อง V3.0
  - ลองเข้าโหมดอัปเดต firmware (กดปุ่มค้างตอนเสียบ USB) แล้วโปรแกรมไม่ขึ้นให้อัปเดต และบอร์ดยังขึ้นเป็นอุปกรณ์ปกติ (`0415:0115`) ไม่ได้ลองต่อ
  - จึงแก้ firmware ESP32 เป็นแบบรวมคำสั่ง: ฝั่งบอร์ด 9600 ตั้งแต่บูต, เก็บค่าล่าสุดของแต่ละช่องแล้วส่งเมื่อบรรทัดก่อนหน้าส่งหมด (ไม่มีคิว), T = เวลาส่งหนึ่งบรรทัด (ขั้นต่ำ 20 ms; T2000 ตอนเริ่มคงไว้)
  - 18 ช่องพร้อมกันอัปเดตได้ประมาณ 7 ครั้ง/วินาที ท่าเดินจึงหยาบกว่าผ่าน USB ตรง
- **กลับมาใช้ USB ตรง (12 ธ.ค. ประมาณ 18:40):** `real.launch.py` ผ่าน `/dev/serial/by-id/usb-RTrobot_…` ยืนท่าเริ่มต้นได้และเดินด้วย teleop คีย์บอร์ดได้ (ผู้ใช้ยืนยัน)
  - รอบนี้บอร์ดต่อผ่าน USB hub (GenesysLogic)
  - **หลุดอีกครั้ง** ประมาณ 35 s หลัง activate ระหว่างเดิน (18:41:20): kernel `usb 3-5-port1: disabled by hub (EMI?)` แล้ว `serial write: Input/output error`
    - หลังหลุดบอร์ดต่อกลับเองไม่ได้ (`device descriptor read/64, error -32/-110`) และ hub ทั้งตัวหลุดตามที่ 18:41:57
    - อาการเหมือนเดิม: หลุดเฉพาะตอน servo ทำงาน ข้อความ EMI ชี้ว่าสัญญาณรบกวนเข้าลิงก์ USB
- **ROS ผ่าน ESP32 ที่ 9600 (12 ธ.ค. 18:45):** flash firmware แบบรวมคำสั่งแล้ว `real.launch.py servo_port:=/dev/serial/by-id/usb-Silicon_Labs_CP2102_…` **ยืนท่าเริ่มต้นได้และเดินได้** (ผู้ใช้ยืนยัน) ไม่ต้องแก้โค้ด ROS
  - **ผู้ใช้ยืนยันว่าเดินผ่าน ESP32 แล้วไม่หลุด** (ทาง USB ตรงหลุดภายในประมาณ 35 s) จึงใช้ทางนี้เป็นค่าเริ่มต้นสำหรับหุ่นจริง
  - สรุปสาเหตุที่น่าจะเป็น: สัญญาณรบกวนจาก servo เข้าลิงก์ USB ของบอร์ด ลิงก์ UART ผ่าน ESP32 ทนกว่า (ยังไม่ได้ isolate กราวด์)
  - ทางยาว ถ้าต้องการความละเอียดของท่าเดินที่ 115200: USB isolator (เช่น ADuM3160) ที่ USB ของบอร์ด
  - ระหว่างทดสอบ ESP32 เองหลุดจาก USB 2 ครั้ง (17:36, 17:46) ยังไม่ทราบว่าผู้ใช้ถอดเองหรือไม่ และกราวด์ยังต่อถึงกัน (ไม่ได้ isolate)

- **ตั้ง UART ของบอร์ดเป็น 115200 สำเร็จ (12 ธ.ค. ช่วงค่ำ):** ผู้ใช้ตั้งในโปรแกรม RTrobot ได้ ยืนยันด้วย ch3 ที่ 115200 ผ่าน ESP32
  - flash firmware ESP32 ให้ส่งฝั่งบอร์ดที่ 115200 ตั้งแต่บูต (ยังรวมคำสั่งไว้ แต่ที่ 115200 บอร์ดได้ทุกบรรทัด ~50 ครั้ง/วินาที)
  - **ผู้ใช้ยืนยันว่ารัน ROS ผ่าน ESP32 ที่ 115200 ใช้งานได้** → ใช้เป็นค่าเริ่มต้นแทน 9600
  - ผลวิเคราะห์ด้านล่างที่อิง 9600 (ประมาณ 7 ครั้ง/วินาที) จึงไม่ใช่ข้อจำกัดแล้ว

## สั่งบอร์ดจาก UART ของ RPi 5 โดยตรง (14 ธ.ค. 2569, ต่อสายแล้ว ยังไม่ทดสอบ)
- ผู้ใช้ตัดสินใจให้ RPi 5 ส่งคำสั่งไปบอร์ดเองแทน ESP32 (ข้อเสนอ Pico ตัดทิ้ง)
- ต่อสาย: **ขา 8 (GPIO14, TXD0) → RX (TTL) ของบอร์ด**, ขา 6 (GND) → GND; ไม่ต่อ TX ของบอร์ดกลับ (กัน 5 V เข้า GPIO 3.3 V)
  - เดิมต่อที่ GPIO27 (ขา 13) แต่ขานั้นไม่มี UART ใน overlay มาตรฐานของ RPi 5 จึงย้ายมาที่ขา 8
- ตั้งค่า: `dtparam=uart0=on` ใน `/boot/firmware/config.txt` → `/dev/ttyAMA0` (console debug ของ RPi 5 อยู่ที่ `ttyAMA10`); user อยู่ในกลุ่ม `dialout`
- ไม่ต้องแก้โค้ด ROS และไม่ต้องรวมคำสั่งแบบ ESP32: ที่ 115200 บรรทัด 18 ช่อง (~140 byte) ใช้ ~12 ms < รอบ 20 ms
  - รัน `real.launch.py servo_port:=/dev/ttyAMA0`
- ESP32 ยังเป็นค่าเริ่มต้นจนกว่าทางนี้จะเดินได้ไม่หลุด
- **เตรียมชุดติดตั้งแล้ว (14 ธ.ค.) รวม Pico 2W + IMU บน RPi 5:** `rpi5_setup/` (`setup_rpi5.sh`, `check_rpi5.sh`, udev `99-hexapod.rules`) และ `hexapod_bringup/launch/rpi5.launch.py`
  - udev: `/dev/hexapod_servo` (= `ttyAMA0`), `/dev/hexapod_imu` (Pico MicroPython 2e8a:0005)
  - `rpi5.launch.py` = `real.launch.py` กับ `servo_port:=/dev/hexapod_servo use_imu:=true imu_port:=/dev/hexapod_imu use_rviz:=false`
- **ติดตั้งบน RPi 5 แล้ว (14 ธ.ค.):** repo `~/Autonomous-Surface-Adaptive-Gait-System-for-a-Hexapod-Robot` branch `p6-manual-hardware`; rosdep + build ครบ 11 แพ็กเกจ; รีบูตแล้ว `check_rpi5.sh` ผ่านทุกข้อ
  - **พบว่า Ubuntu ใช้ ttyAMA0 เป็น console:** `enable_uart=1` ทำให้ `console=serial0` กลายเป็น `console=ttyAMA0` และมี `serial-getty@ttyAMA0` (login prompt) จับพอร์ต → ลบออกจาก `cmdline.txt` และ mask getty แล้ว (สำรอง `.bak-hexapod`)
  - GPIO14 เป็น uart0 อยู่แล้ว (`enable_uart=1`); เพิ่ม `dtparam=uart0=on` ไว้ด้วย
  - Pico 2W (MicroPython 1.29.0, RP2350) → `/dev/hexapod_imu`; สายเส้นแรกเป็นสายชาร์จอย่างเดียว ต้องเปลี่ยนสาย; I2C เจอ 0x68 (ICM20948) และ 0x5c (LPS22HB)
  - `pico_imu_node.py` บน RPi 5: `/imu/data_raw` ≈ 49.5 Hz, accel ตอนวางนิ่ง ≈ (0.87, −0.57, 9.93) m/s²
  - ไฟเลี้ยง RPi 5: `get_throttled = 0x0`
  - **สั่ง servo ผ่าน ttyAMA0 ได้แล้ว:** `joint_sweep.py --port /dev/hexapod_servo` ขยับครบ 18 ข้อ (ผู้ใช้ยืนยัน); ครั้งแรกไม่ขยับทั้งที่ตัวนับ tx ของ UART0 เพิ่ม (`/proc/tty/driver/ttyAMA`) จึงเป็นปัญหาฝั่งสาย/ไฟของบอร์ด ซึ่งผู้ใช้แก้แล้ว
  - โน้ตบุ๊ก (172.20.10.4) กับ RPi 5 (172.20.10.2) วงเดียวกัน `ROS_DOMAIN_ID=69` ค้นหากันเจอ: หุ่นรันบน RPi 5, teleop/RViz รันบนโน้ตบุ๊ก
  - **ยังไม่ได้:** รัน `rpi5.launch.py` เต็ม, เดินเพื่อดูการหลุด; ~~ทิศการติดตั้ง IMU บนลำตัวยังเป็น `imu_rpy = 0 0 0` ต้องวัดจริง~~ วัดแล้ว 15 ธ.ค. (ดูหัวข้อ "ทิศการติดตั้ง IMU")
- ข้อควรระวัง: ไฟเลี้ยง RPi 5 (5 V/5 A) ควรแยกจากไฟ servo; Pico (IMU) และ D435i ยังเป็น USB ใกล้ servo; กราวด์ยังไม่ isolate

## ทิศการติดตั้ง IMU บนหุ่นจริง (15 ธ.ค. 2569)
- รัน `rpi5.launch.py` บน RPi 5 ครบชุดแล้ว (servo + IMU), RViz บนโน้ตบุ๊ก
- **พบ:** `real.launch.py` สร้าง URDF ด้วย `use_sensors:=false` จึงไม่มี `imu_link` ใน TF (comment เดิมบอกว่ามี) → RViz ทิ้ง `/imu/data` ทั้งหมด
  - แก้: `real.launch.py` ส่ง static TF `body_link → imu_link` เมื่อ `use_imu:=true` (arg `imu_xyz`, `imu_rpy`)
- **yaw ของ Madgwick ใช้ไม่ได้** (`use_mag: false`): ค่าเริ่มต้นเท่ากับทิศที่บอร์ดเอียง (≈ −40°) ไม่ใช่ทิศหุ่น; `state_estimator` ใช้แค่ roll/pitch จึงไม่กระทบ
- วัดด้วย accel ดิบ (ยกด้านหน้า / ยกด้านซ้าย / หมุน 180°, 2 รอบ):
  - ยกด้านหน้า → ax เพิ่ม, ยกด้านซ้าย → ay เพิ่ม: **แกน IMU ตรงกับ `body_link` (yaw = 0)** ความเบี้ยวที่เห็น 2.5–10° เป็นความคลาดเคลื่อนจากการยกด้วยมือ
  - ก่อน/หลังหมุน 180°: เอียงคงที่ roll ≈ −4.5°, pitch ≈ −5.0° (รอบแรก −6.3°/−4.4°), พื้นเอียง < 1.5°; ผู้ใช้ยืนยันว่า**บอร์ด IMU เอียง ไม่ใช่ลำตัว**
  - ท่าราบเปลี่ยนได้ ~1° หลังยกแล้ววางใหม่ (เท้า/servo ไม่กลับท่าเดิมเป๊ะ)
- **ตัดสินใจ (ผู้ใช้เลือก):** เก็บค่าไว้เฉพาะหุ่นจริง — `REAL_IMU_RPY = "-0.0785 -0.0873 0.0"` ใน `real.launch.py` (xacro / Gazebo คง `0 0 0`)
  - `state_estimator_node` มีพารามิเตอร์ใหม่ `mount_rpy` หมุน gyro/accel เข้าแกน `body_link` ก่อน filter; `real.launch.py` ส่ง `imu_rpy` ชุดเดียวกับ TF
  - ตรวจแล้ว: หลังแก้ `/state/attitude` ตอนวางราบ ≈ roll 0.3°, pitch −0.2° (ก่อนแก้ ≈ −4.5°/−5°)
- **IMU หันตรงหน้าหุ่นใน RViz (15 ธ.ค.):** ซอร์ส `imu_filter_madgwick` (`stateless_orientation.cpp`) ตอนไม่มี mag ใช้ "เหนือ" สมมติ `E = (A.y, A.x, 0)` จาก accel แรก → yaw ตั้งต้นสุ่มตามทิศที่บอร์ดเอียง
  - `state_estimator_node` พารามิเตอร์ `publish_body_imu` (เปิดใน `real.launch.py`) → `/imu/body` (frame `body_link`): หัก `mount_rpy` ออก, yaw = 0 ที่ข้อความแรก; ตั้งใหม่ด้วย service `/state_estimator_node/zero_yaw` (`std_srvs/Trigger`)
  - RViz: Imu display ที่ `/imu/body` ผู้ใช้ยืนยันว่าตรงหน้าหุ่นแล้ว
- **yaw drift:** gyro z เหลือ bias 0.078°/s หลัง calibrate 2 s ตอนเริ่ม (ช่วงเดียวกับที่ servo ขยับเข้าท่ายืน) → yaw ลอย ~20° ใน 4 นาที
  - `pico_imu_node.py` เพิ่ม `gyro_bias_tracking` (ค่าเริ่มต้นเปิด): ทุก ~1 s ถ้า gyro นิ่ง (sd < 0.008 rad/s และห่าง bias ≤ 0.01 rad/s) ขยับ bias เข้าหาค่าเฉลี่ย 20%
  - วัดหลังแก้: หุ่นนิ่ง 90 s yaw อยู่ในช่วง 0.14–0.38° (เดิมจะลอย ~8°); ขณะเดิน/หมุน bias ไม่ถูกปรับ; หมุนช้ากว่า 0.57°/s นาน ๆ จะถูกเรียนเป็น bias
- ถ้าถอดหรือย้ายบอร์ด IMU ต้องวัดใหม่ (กลับมาอ่าน accel ตอนวางราบ ก่อน/หลังหมุน 180°)

## ความเร็วเดินบนหุ่นจริง (12 ธ.ค. 2569)
- ผู้ใช้เห็นว่าเดินช้ามากแม้ตั้ง 100% และ coxa ขยับน้อย
- **วัดด้วยพอร์ตจำลอง** (`real.launch.py` กับ pty, เดินหน้า 10 s, จำลองการรวมคำสั่งของ ESP32 ที่ 9600):
  - coxa แกว่ง 55 µs (≈ 5°) ที่ 30% และ 187 µs (≈ 17°) ที่ 100% เท่ากันทั้งที่ plugin ส่งและที่ถึงบอร์ด → **ESP32 ไม่ได้ลดระยะก้าว**
  - บอร์ดได้คำสั่งประมาณ 7 ครั้ง/วินาที (tripod 1 รอบ ≈ 6 ครั้ง, ช่วงยกขาประมาณ 3 ครั้ง)
- **ความเร็วสูงสุดถูกจำกัดตามการออกแบบ:** `max_stride_m` 50 mm, `max_linear_x_m_s` 0.10 m/s (tripod 100% = 10 cm/s; teleop เริ่มที่ 30% = 3 cm/s)
- **sweep offline** (tripod/ripple, ลำตัว 85/100/115 mm, ยกเท้า 20/35 mm, ก้าว 50–100 mm, รอบ ×1.0/×1.2, 7 คำสั่งที่ขีดจำกัด):
  - ความเร็วข้อต่อสูงสุดแปรตามความเร็วเดิน ไม่ว่าจะได้มาจากก้าวยาวขึ้นหรือรอบสั้นลง: tripod 0.105 m/s → 3.2–3.3 rad/s (= 0.9 × 3.65)
  - **เพิ่มระยะก้าวจึงไม่ได้ความเร็วเพิ่ม** ถ้าไม่ยอมให้ข้อต่อเกินขีดจำกัด servo: ก้าว 60 mm รอบ ×1.2 ก็ได้ 0.105 m/s เท่าเดิม
  - ไม่แก้ `max_stride_m` / `max_linear_x_m_s`
- **สิ่งที่แก้:** `real.launch.py` `max_velocity` 2.0 → **3.3 rad/s** เพราะ tripod 100% ต้องการประมาณ 3.2 rad/s (ที่ femur/tibia ช่วงยกขา); ค่า 2.0 ทำให้ขาก้าวไม่ครบที่ความเร็วสูง
  - ระยะแกว่งของ coxa ไม่เปลี่ยน (coxa ไม่ได้ชนขีดจำกัด 2.0) ผลจะเห็นที่ femur/tibia
- **ข้อขัดกับเอกสารเดิม (ยังไม่แก้):** บันทึกนี้และ `real.launch.py` บอกว่า "ลำตัว 85 mm / ยก 35 mm ให้ femur ≤ ประมาณ 65°" แต่ sweep พบว่าเป็นจริง**เมื่อใช้ทีละค่า**เท่านั้น
  - ลำตัว 85 mm + ยก 20 mm → femur ≤ 65°; ลำตัว 100 mm + ยก 35 mm → ≤ 64°
  - **ลำตัว 85 mm + ยก 35 mm พร้อมกัน → femur 77–80° เกินขีดจำกัด 70°** (plugin จะ clamp)
  - ใช้งานปกติไม่เจอ เพราะ teleop เปลี่ยนแค่ความสูงลำตัว ยกเท้าคงที่ 20 mm
- ยังไม่ได้วัดความเร็วเดินจริงบนพื้น (เช่น จับเวลาเดิน 50 cm)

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
   - ทางเลือกผ่าน ESP32 (12 ธ.ค.): ตั้ง UART ของบอร์ดเป็น 115200 ในโปรแกรม RTrobot แล้วรัน `real.launch.py servo_port:=/dev/serial/by-id/usb-Silicon_Labs_CP2102_USB_to_UART_Bridge_Controller_0001-if00-port0` และดูว่ายังหลุดตอนเดินหรือไม่
6. ภายหลัง:
   - ติดตั้ง Limit Switch และ e-stop
   - ต่อ D435i เข้า stack (P2)
   - วัดแรงบิดและความเร็วของ servo ที่ 6 V
   - แก้ `tools/mass_budget.yaml` ให้ตรงกับบอร์ดและ IMU ชุดใหม่ (เดิมคิดมวลของ PCA9685 และ BNO055)
   - เปลี่ยน noise model ของ IMU ใน Gazebo จาก BNO055 เป็น ICM20948

แหล่งอ้างอิง: [Tiankong RC TD-8135MG](https://www.tiankongrc.com/sale-51835036-tiankongrc-td-8135mg-35kg-360-degree-continuous-rotation-servo-digital-coreless-500-s-2500-s-large-t.html), [SharingWin TD-8135MG](https://sharingwin.com/product/35kg-digital-waterproof-rc-servo-copy/)
