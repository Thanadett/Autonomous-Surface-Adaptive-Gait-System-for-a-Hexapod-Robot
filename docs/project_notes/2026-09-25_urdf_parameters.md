# URDF ของ Hexapod: สรุปพารามิเตอร์และสมมติฐาน (24 ก.ย. 2026, ปรับ 25 ก.ย. 2026 17:30)

แหล่งที่มา: `final1.SLDASM` → STEP AP214 (`hexapod_final1_export.STEP`) → แพ็กเกจ ROS 2 `hexapod_description`
ตำแหน่งไฟล์:
- ใช้งานจริง (ตั้งแต่ 25 ก.ย.): เครื่อง mymind `~/49x_Hexapod/ros2_ws/src/hexapod_description/` (แทนที่ URDF draft-1 เดิมแล้ว)
- ต้นฉบับที่สร้าง: เครื่อง Windows `Downloads\assem_full_body-...\assem_full_body\hexapod_description\` (ชื่อขา LF..RR ยังไม่ได้ปรับให้เข้ากับ ros2_ws; มีไฟล์ STEP ที่ `tools/gen.py` ต้องใช้)
- สำรองของเดิม: `~/49x_Hexapod/backup_before_final1_urdf/`, `backup_step1_e1/`, `backup_ik_switch/`, `backup_params_update/`, `backup_step2/`, `backup_stance_fix/`, `backup_electronics_inside/` (ทุกโฟลเดอร์มี COLCON_IGNORE)

## Kinematics (ขาทั้ง 6 ข้างเหมือนกัน คลาดเคลื่อน < 0.1 mm)
- จุดติดตั้ง coxa (base_link, REP-103): (±103.0, ±60.1, 6.0) mm ที่ yaw ±45°/±135° และ (0, ±92.3, 6.0) mm ที่ yaw ±90°
- Coxa: 56.85 mm ในแนวราบ, −19.44 mm ในแนวดิ่ง (แกน coxa → แกน femur)
- Femur: 80.00 mm
- Tibia: 130.03 mm (แกน tibia → ศูนย์กลางลูกบอลที่เท้า) เยื้องด้านข้าง 2.0 mm; รัศมีลูกบอลที่เท้า 16.3 mm
- ท่าศูนย์: coxa ชี้ออกในแนวรัศมี, femur อยู่ในแนวระดับ, tibia ชี้ลงตรง → base_link สูงจากพื้น 159.8 mm
- ทิศบวก: coxa = CCW เมื่อมองจากด้านบน, femur = ยกขึ้น, tibia = เหวี่ยงเท้าออก/ขึ้น (**ตรงข้ามกับ URDF draft-1**)
- ผลตรวจสอบ: FK ที่มุมตาม CAD ตรงกับ CAD ภายใน 0.08 mm; mesh คลาดจากผิว CAD < 0.85 mm

## การตั้งชื่อใน ros2_ws (ปรับจากแพ็กเกจต้นฉบับ 25 ก.ย.)
- ขา: front_left, middle_left, rear_left, front_right, middle_right, rear_right (= `hexapod_kinematics.LEGS`); ชื่อย่อ LF..RR เหลือเฉพาะใน tools/ และชื่อ property ของ mount
- Link: `base_link` (root ไม่มีมวล) → fixed identity → `body_link` → `<leg>_{coxa,femur,tibia,foot}_link`; `battery_link`, `compute_link`, `power_link` ใต้ลำตัว; `imu_link`, `camera_link`, `camera_optical_frame`
- Gazebo topic: `imu/data`, `camera`, `foot_contacts/<leg>`, `odom_tf` (OdometryPublisher ground truth ใช้วัดผลเท่านั้น)
- xacro args: `use_sim`, `use_sensors`, `use_ros2_control`, `use_electronics` (ค่าเริ่มต้น true), `controllers_file`, `fixed_base`, `fixed_base_z`, `payload_*`

## การตัดสินใจฮาร์ดแวร์ (ผู้ใช้ยืนยัน 25 ก.ย. 2569)
| หัวข้อ | ค่าที่ตัดสินใจ | ค่าในโมเดล / หมายเหตุ |
|---|---|---|
| แรงดันเซอร์โว | 6.0 V | effort 3.29 N·m, velocity 3.65 rad/s = **ประมาณเชิงเส้น** ระหว่างจุด datasheet 4.8 V (32.7 kg·cm, 0.32 s/60°) และ 8.4 V (35.2 kg·cm, 0.22 s/60°) เพราะไม่มีจุด 6 V ที่เผยแพร่ ต้องยืนยันด้วยการวัด; stall 2.8 A @4.8 V, 3.8 A @8.4 V |
| แบตเตอรี่ | BT LiPo 3S 11.1 V 7200 mAh 80C, XT60, 45 × 138 × 32 mm, 402 g (ก้อนเดียว) | อยู่**ภายในโครงลำตัว** ร่องกลาง (พื้น z −17 mm) ตามยาวแกน x (ปรับ 25 ก.ย. 17:30 ตามผู้ใช้; เดิมวางใต้ลำตัว) |
| จ่ายไฟ | PCB ออกแบบเอง: regulator 6.0 V 2 ตัวแยกกันสำหรับเซอร์โว + BEC 5 V ให้ RPi 5 | มวล PCB ~65 g เป็นค่าประมาณ |
| บอร์ดขับเซอร์โว | ~~PCA9685 × 2 ผ่าน I2C~~ → **บอร์ด servo 24 ช่อง V3.0 ผ่าน UART (10 ธ.ค. 2569)** | ดู `2026-12-10_hardware_bringup.md` |
| IMU | ~~BNO055~~ → **ICM20948 + LPS22HB ผ่าน Pico 2W (10 ธ.ค. 2569)**; noise model ใน Gazebo ยังเป็นของ BNO055 | 100 Hz (fusion), noise จาก datasheet Bosch: accel 150 µg/√Hz → 0.0104 m/s², gyro 0.014 °/s/√Hz → 0.0017 rad/s (แบนด์วิดท์ noise 50 Hz) |
| Depth camera | D435i ขอบหน้าบนลำตัว **ก้ม 28°** (คำนวณ) | 424 × 240 @ 30 fps, HFOV 87° (VFOV 56.5°), 0.105–3.0 m; มองพื้นตั้งแต่ 0.21–0.25 m หน้า base_link ถึงขอบฟ้า ครอบคลุมช่วง look-ahead 0.3–1.0 m ทุก stance 70–135 mm (margin ~8° สำหรับลำตัวเอียง); Min-Z ที่ 424 × 240 ≈ 0.105 m (datasheet), ที่ความละเอียดสูงสุด ~0.28 m |
| ปลายเท้า | พิมพ์ TPU | มวล TPU 1.21 g/cm³; `foot_mu` คง 1.0 เพื่อให้พื้นเป็นตัวแปรควบคุมใน E3 (μ จริงของ TPU = หัวข้อ Sim-to-Real) |
| การพิมพ์ | Bambu Lab A1, หัว 0.4 mm, 4 walls, honeycomb 40% | fill factor ต่อชิ้น 0.64–1.00 จาก shell model (t = 1.5 mm) |
| Safety factor มวล | ใช้ | × 1.15 กับทุก link และอุปกรณ์ประมาณ ยกเว้นแบตเตอรี่ (น็อต สายไฟ ขั้วต่อ กาว limit switch) – ค่า 1.15 เป็นค่าที่ Claude เลือก แก้ได้ใน `tools/mass_budget.yaml` |

## มวล (โมเดล 25 ก.ย., `doc/mass_budget.md`)
- อุปกรณ์ในลำตัว (battery/compute/power_link) เป็น link มีแต่มวล ไม่มี collision/visual (แสดงได้ด้วย `show_electronics:=true`); บอร์ดวางบนชั้นข้าง y ±45 mm, z −1 mm; โพรงวัดจาก mesh: ร่องกลาง |y| < 22 mm พื้น −17 mm, ชั้นข้าง 22–52 mm พื้น −1 mm, เพดาน +36–38 mm – ตำแหน่งจริงต้องยืนยัน
- **รวม 4.15 kg**: ลำตัว 0.97 kg (รวมเซอร์โว coxa 6 ตัว), ขา 6 ข้าง 2.52 kg (ข้างละ coxa 148 + femur 80 + tibia 167 + foot 25 g), อิเล็กทรอนิกส์ 0.66 kg (แบต 402, RPi 5 + cooler 76, PCB ไฟ + PCA9685 95, D435i 83, BNO055 3 g หลังคูณ SF)
- เดิม (gen.py, PETG × 0.70, ไม่มีอิเล็กทรอนิกส์) 2.92 kg; CoM ที่ท่าศูนย์ (2.1, −0.2, −14.7) mm จาก base_link (เดิม −20.1 mm เมื่อวางอุปกรณ์ใต้ลำตัว)
- เครื่องมือ: `tools/mass_budget.yaml` + `tools/mass_budget.py` สร้าง `urdf/hexapod_properties.xacro` จาก `hexapod_properties.gen.xacro` (ผลของ gen.py) โดย scale มวลและ inertia ต่อ link (คง CoM ของ gen.py); ถ้ารัน gen.py ใหม่ด้วย STEP ให้รัน mass_budget.py ต่อ
- แรงบิดสถิต femur ขณะยืน 3 ขา ≈ 1.09 N·m (33% ของ 3.29 N·m), 5 ขา 0.65 N·m (20%)
- ระยะใต้ท้อง (ผิวล่างลำตัว z −30 mm): 56 / 86 / 121 mm ที่ stance 70 / 100 / 135 mm → ขีดจำกัดความสูงสิ่งกีดขวางใน E5

## การเปลี่ยนแปลงใน hexapod_locomotion ที่เกี่ยวข้อง
- IK: analytic เป็นค่าเริ่มต้น (DLS สำรอง + branch-flip guard 0.3 rad/tick)
- Cycle time แยกตาม Gait (`gait.yaml`): tripod 0.95 s, ripple 1.20 s, wave 2.40 s → ความเร็วข้อต่อสูงสุด ≤ 90% ของ 3.65 rad/s ทุกคำสั่งถึง 0.10 m/s, 0.4 rad/s และ stance 70–135 mm (tripod 2.71, ripple 3.25, wave 3.25 rad/s); ความเร็วเดินสูงสุด tripod 100, ripple 62, wave 25 mm/s (stride สูงสุด 50 mm)
- ข้อจำกัดที่เหลือ: **ขณะสลับ Gait ที่ความเร็วสูง** ความเร็วข้อต่อยังพุ่งถึง 150% ของขีดจำกัด (ก่อนแก้ cycle time 302%) ที่ 25 mm/s ไม่เกิน 65% → ต้องแก้ใน Step 7 (เช่นลดความเร็วระหว่าง blend)

## ผล smoke test บนเครื่องจริง (25 ก.ย. 2569 16:37, หลังปรับพารามิเตอร์ฮาร์ดแวร์): 17 PASS / 0 FAIL
- ยืน: base_link z = 116.3 mm (ไม่ทรุดแม้มวลเพิ่มเป็น 4.15 kg), roll/pitch 0.0°; contact ครบ 6 เท้า
- อัตราข้อมูล (sim time): IMU 100.0 Hz, joint_states 100.0 Hz, depth 30.3 Hz, camera_info 30.3 Hz, point cloud 16.8 Hz (เดิม 11.7 Hz ที่ความละเอียดสูงกว่า)
- เดินที่คำสั่ง 25 mm/s (12 s sim): Tripod 21.8 mm/s (87%), ลำตัวต่ำสุด 115.2 mm; Wave 19.0 mm/s (76%), เอียงสูงสุด 0.7°, ลำตัวต่ำสุด 113.7 mm
- เทียบรอบ 14:03 (มวล 2.92 kg, คำสั่ง 30 mm/s): Tripod 26.2 mm/s (87%), Wave 20.2 mm/s (67%) → สัดส่วนของ Wave ดีขึ้นหลังใช้ cycle time แยก Gait (สอดคล้องกับสมมติฐานว่าเดิมถูกจำกัดด้วยความเร็วเซอร์โว; ยืนยันเชิงปริมาณใน E2)
- E1 quick (Gazebo, analytic, n = 30): foot-tip error 0.01 ± 0.01 mm, max 0.02 mm; spawner โหลด controller ปกติ

## ปัญหาสภาพแวดล้อมบนเครื่อง mymind
- `build/` + `install/` เก่าทำให้ `--symlink-install` ล้ม → สคริปต์ใช้ `build_final1/` + `install_final1/` อัตโนมัติ (ใช้งานเอง: `source install_final1/setup.bash`)
- `python3` บน PATH เคยชี้ `~/.local/bin/python3.11` → สคริปต์บังคับ `/usr/bin/python3` (3.12)
- device_commit_files เคยรายงานสำเร็จแต่เนื้อไฟล์ไม่เปลี่ยน → หลังเขียนต้อง stage กลับมาเทียบทุกครั้ง
- **Gazebo ค้างข้ามรอบ (พบ 25 ก.ย. 16:27):** `gz sim` (Ruby wrapper) ไม่ปิดภายใน 5 s หลัง SIGINT → launch ส่ง SIGTERM แต่ gz server ลูกยังค้าง รอบถัดไป spawner ขึ้น "Controller already loaded … Failed to configure controller" และคุยกับหุ่นตัวเก่า (smoke test 7/17: ไม่มี IMU/กล้อง/contact, z = 0) → แก้ด้วย `scripts/sim_guard.sh` (ใช้ใน sim_smoke_test.sh และ run_e1.sh): ปิด process จำลองที่ค้างของผู้ใช้ก่อนเริ่ม, ตั้ง `GZ_PARTITION` ใหม่ทุกรอบ, หยุดถ้ายังมี `/controller_manager` อื่น, ปิดทั้ง process group + orphan หลังจบ ข้อความ "gazebo-1 failed to terminate" ที่ยังเห็นใน log ไม่มีผลแล้ว; ถ้ารัน `ros2 launch` เองนอกสคริปต์ต้องตรวจ `pgrep -af "gz sim"` ก่อน

## ค่าที่ยังต้องยืนยัน / TODO
1. ทิศด้านหน้าของหุ่น: สมมติเป็น +Z ของ SolidWorks
2. วัดแรงบิดและความเร็วเซอร์โวที่ 6.0 V จริง (ตอนนี้ประมาณเชิงเส้น)
3. ชั่งชิ้นพิมพ์และอุปกรณ์จริงแล้วแก้ `tools/mass_budget.yaml` (fill factor/มวล, RPi 5 + cooler, PCB, D435i ~72 g ยังไม่ยืนยันจาก datasheet)
4. หาความสัมพันธ์ระหว่าง servo neutral (1500 µs) กับท่าศูนย์ของ URDF เพื่อตั้ง joint limit
5. ตำแหน่งจริงของ IMU (ICM20948 บน Pico 2W), bracket กล้อง (ยืนยันมุม 28° และขาหน้าไม่บังภาพ), layout ถาดอุปกรณ์ใต้ลำตัว
6. รัน gen.py ใหม่ด้วย STEP (เครื่อง Windows) เพื่อได้ CoM/inertia ต่อชิ้นที่แม่นยำ แล้วรัน mass_budget.py
7. ผู้ใช้ต้องลบเอง: `ros2_ws/build/`, `ros2_ws/install/` (ของเก่า) และไฟล์ draft-1 ใน `src/hexapod_description` (config/*.yaml เก่า 3 ไฟล์, rviz/hexapod.rviz, urdf/feet.xacro, ros2_control.xacro, hexapod.canonical.urdf, urdf/cad/, meshes/visual/*.STL 19 ไฟล์) และ `scripts/generate_cad_urdf.py`

แหล่งอ้างอิงสเปก: Bot'n Roll TD-8135MG (botnroll.com), Bosch BNO055 datasheet (bosch-sensortec.com), Intel/RealSense D435i product pages + tech spec (intel.com, realsenseai.com, codico.com)
