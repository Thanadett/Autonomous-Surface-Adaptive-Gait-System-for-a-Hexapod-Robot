# RPi 5 เป็นคอมพิวเตอร์บนหุ่น (servo ผ่าน UART + IMU ผ่าน Pico 2W)

สถานะ: เตรียมไว้ 14 ธ.ค. 2569 **ยังไม่ได้ทดสอบบนหุ่น** ESP32 (`esp32_servo_bridge/`) ยังเป็นทางสำรอง

    RPi 5 ขา 8 (GPIO14, UART0 TX) ──> RX (TTL) ของบอร์ด servo   → /dev/ttyAMA0 = /dev/hexapod_servo
    RPi 5 ขา 6 (GND)              ──> GND ของบอร์ด servo
    RPi 5 USB                     ──> Pico 2W (MicroPython) + ICM20948/LPS22HB  → /dev/hexapod_imu

- ไม่ต่อ TX ของบอร์ดกลับเข้า RPi (open loop และกัน 5 V เข้า GPIO 3.3 V)
- ถอด USB ของบอร์ด servo ออก แล้วเลี้ยงไฟ CPU ของบอร์ด 5 V แยก (VDD หรือ VCC บน header UART)
- Pico ต้องมี MicroPython อยู่แล้ว (`pico_imu_node.py` ส่ง `pico_stream.py` ขึ้นไปรันเองทุกครั้ง ไม่ต้อง flash); สาย I2C SDA=GP6, SCL=GP7
- ไฟเลี้ยง RPi 5 ควรเป็น 5 V/5 A แยกจากไฟ servo 6 V (กราวด์ร่วม); `check_rpi5.sh` ดู under-voltage ให้

## ติดตั้ง (ครั้งเดียว บน RPi 5: Ubuntu 24.04 + ROS 2 Jazzy)
    cd <repo> && git pull                # บน RPi 5 ตัวนี้: ~/Autonomous-Surface-Adaptive-Gait-System-for-a-Hexapod-Robot
    ./rpi5_setup/setup_rpi5.sh          # UART0, udev, dialout, rosdep, colcon build (ใช้เวลานาน)
    sudo reboot
    ./rpi5_setup/check_rpi5.sh          # ตรวจพอร์ต, ขา GPIO14, Pico ตอบ, ROS build, ไฟเลี้ยง
    ./rpi5_setup/check_rpi5.sh --wiggle # หุ่นบนแท่น: ขยับ ch3 หนึ่งครั้ง

สิ่งที่ `setup_rpi5.sh` แก้ในระบบ:
| ไฟล์ | แก้อะไร |
|---|---|
| `/boot/firmware/config.txt` | เพิ่ม `dtparam=uart0=on` (สำรองเป็น `.bak-hexapod`) |
| `/boot/firmware/cmdline.txt` | ลบ `console=serial0` / `console=ttyAMA0` (สำรองเป็น `.bak-hexapod`): บน Ubuntu `enable_uart=1` ทำให้ serial0 = `ttyAMA0` ข้อความ kernel จะไปที่บอร์ด servo |
| `serial-getty@ttyAMA0` | mask (login prompt บนพอร์ตเดียวกับบอร์ด); login ใช้ ssh หรือจอ (tty1) |
| `/etc/udev/rules.d/99-hexapod.rules` | `/dev/hexapod_servo`, `/dev/hexapod_imu` (Pico MicroPython 2e8a:0005) |
| กลุ่ม `dialout` | เพิ่ม user |

## รันหุ่น
    source /opt/ros/jazzy/setup.bash && source <repo>/ros2_ws/install/setup.bash
    ros2 launch hexapod_bringup rpi5.launch.py                  # servo + IMU (/imu/data, /state/attitude)
    ros2 launch hexapod_bringup rpi5.launch.py use_imu:=false   # ไม่มี Pico

    # terminal ที่ 2 (ssh เข้า RPi ก็ได้)
    ros2 run hexapod_locomotion teleop_keyboard --ros-args -p min_stance_height_m:=0.085 -p speed_fraction:=0.3

- ตอนเริ่ม วางหุ่นนิ่งประมาณ 2 วินาที (IMU calibrate gyro bias)
- RViz: รันบนโน้ตบุ๊กที่อยู่วง network เดียวกันและ `ROS_DOMAIN_ID` เดียวกัน
- ดูว่าหลุดหรือไม่ตอนเดิน: `dmesg -w` อีก terminal (ทาง USB ตรงของบอร์ดเคยหลุดภายใน ~35 s)

## ยังไม่ได้ทำ / ต้องยืนยัน
- ทิศการติดตั้ง IMU บนลำตัว: URDF ใช้ `imu_xyz = 0 0 0`, `imu_rpy = 0 0 0` (แกน IMU ตรงกับ `body_link`) ต้องวัดจริง
- Pico ยังต่อผ่าน USB ใกล้ servo อาจหลุดจากสัญญาณรบกวนแบบเดียวกับบอร์ด
