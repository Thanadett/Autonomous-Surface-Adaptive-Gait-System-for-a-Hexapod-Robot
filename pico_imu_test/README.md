# Pico 2W + 10-DOF IMU (ICM20948 + LPS22HB) → ROS 2 / rviz2

ต่อ SDA=GP6, SCL=GP7 (Pico ต้องมี MicroPython)

    source /opt/ros/jazzy/setup.bash
    ros2 launch ./imu.launch.py                 # เปิด node + Madgwick + rviz2
    ros2 launch ./imu.launch.py use_mag:=true   # yaw อ้างอิงเข็มทิศ (ต้อง calibrate mag)
    ros2 launch ./imu.launch.py port:=/dev/ttyACM1 rviz:=false

ตอนเริ่ม วางบอร์ดนิ่งๆ ~2 วินาที (calibrate gyro bias)

Topics: /imu/data_raw, /imu/mag, /imu/pressure (ดิบ), /imu/data (มี orientation จาก Madgwick), TF world->imu_link

- `imu_test.py` + `run.py` : ทดสอบอ่านค่าครั้งเดียวผ่านสาย
- `pico_stream.py` : สคริปต์ที่ imu_node.py ส่งขึ้น Pico เอง (ไม่ต้อง flash)
- ถ้า serial ถูกใช้อยู่ (เช่น run.py) ให้ปิดก่อนรัน launch
