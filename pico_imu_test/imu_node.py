#!/usr/bin/env python3
"""อ่านข้อมูลจาก Pico (10-DOF IMU) ผ่าน USB serial แล้ว publish เป็น ROS 2 topics

  /imu/data_raw     sensor_msgs/Imu            (accel m/s^2, gyro rad/s, ไม่มี orientation)
  /imu/mag          sensor_msgs/MagneticField  (Tesla, แกนปรับให้ตรงกับ accel/gyro)
  /imu/pressure     sensor_msgs/FluidPressure  (Pa)
"""
import math, os, time
import rclpy, serial
from rclpy.node import Node
from sensor_msgs.msg import Imu, MagneticField, FluidPressure

G = 9.80665
HERE = os.path.dirname(os.path.abspath(__file__))


class PicoImu(Node):
    def __init__(self):
        super().__init__('pico_imu')
        self.declare_parameter('port', '/dev/ttyACM0')
        self.declare_parameter('frame_id', 'imu_link')
        self.declare_parameter('gyro_calib_samples', 100)
        self.frame = self.get_parameter('frame_id').value
        self.pub_imu = self.create_publisher(Imu, 'imu/data_raw', 10)
        self.pub_mag = self.create_publisher(MagneticField, 'imu/mag', 10)
        self.pub_prs = self.create_publisher(FluidPressure, 'imu/pressure', 10)

        self.ser = serial.Serial(self.get_parameter('port').value, 115200, timeout=0.05)
        self._upload()
        self.bias = [0.0, 0.0, 0.0]
        self.calib = []
        self.ncalib = self.get_parameter('gyro_calib_samples').value
        self.get_logger().info('Calibrating gyro bias — keep the board still...')
        self.create_timer(0.005, self._poll)

    def _upload(self):
        code = open(os.path.join(HERE, 'pico_stream.py'), 'rb').read()
        s = self.ser
        s.write(b'\x03\x03'); time.sleep(0.3)
        s.write(b'\x01'); time.sleep(0.3); s.read_all()      # raw REPL
        s.write(code); s.write(b'\x04')
        self.buf = b''

    def _poll(self):
        self.buf += self.ser.read(4096)
        while b'\n' in self.buf:
            line, self.buf = self.buf.split(b'\n', 1)
            line = line.strip().decode(errors='ignore')
            if line.startswith('D,'):
                try:
                    self._handle([float(x) for x in line.split(',')[2:]])
                except ValueError:
                    pass
            elif line.startswith('Traceback') or 'Error' in line:
                self.get_logger().error('Pico: ' + line)

    def _handle(self, v):
        if len(v) != 10:
            return
        ax, ay, az, gx, gy, gz, mx, my, mz, hpa = v
        gyro = [math.radians(g / 131.0) for g in (gx, gy, gz)]
        if len(self.calib) < self.ncalib:
            self.calib.append(gyro)
            if len(self.calib) == self.ncalib:
                self.bias = [sum(c[i] for c in self.calib) / self.ncalib for i in range(3)]
                self.get_logger().info('Gyro bias [rad/s]: %s — streaming' % self.bias)
            return
        now = self.get_clock().now().to_msg()

        m = Imu()
        m.header.stamp, m.header.frame_id = now, self.frame
        m.orientation_covariance[0] = -1.0                    # ไม่มี orientation
        m.linear_acceleration.x = ax / 16384.0 * G
        m.linear_acceleration.y = ay / 16384.0 * G
        m.linear_acceleration.z = az / 16384.0 * G
        m.angular_velocity.x = gyro[0] - self.bias[0]
        m.angular_velocity.y = gyro[1] - self.bias[1]
        m.angular_velocity.z = gyro[2] - self.bias[2]
        for i in (0, 4, 8):
            m.linear_acceleration_covariance[i] = 0.01
            m.angular_velocity_covariance[i] = 0.001
        self.pub_imu.publish(m)

        mg = MagneticField()
        mg.header.stamp, mg.header.frame_id = now, self.frame
        # AK09916 แกนต่างจาก accel/gyro ของ ICM20948: X=Y_acc, Y=X_acc, Z=-Z_acc
        mg.magnetic_field.x = my * 0.15e-6
        mg.magnetic_field.y = mx * 0.15e-6
        mg.magnetic_field.z = -mz * 0.15e-6
        self.pub_mag.publish(mg)

        p = FluidPressure()
        p.header.stamp, p.header.frame_id = now, self.frame
        p.fluid_pressure = hpa * 100.0
        self.pub_prs.publish(p)

    def destroy_node(self):
        try:
            self.ser.write(b'\x03\x02')                       # หยุดสคริปต์บน Pico
        except Exception:
            pass
        super().destroy_node()


def main():
    rclpy.init()
    node = PicoImu()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
