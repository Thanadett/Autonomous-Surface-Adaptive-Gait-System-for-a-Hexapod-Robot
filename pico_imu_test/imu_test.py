from machine import SoftI2C, Pin
import time, struct

# Waveshare Pico-10DOF-IMU: SDA=GP6, SCL=GP7
# ใช้ SoftI2C เพราะ I2C ฮาร์ดแวร์ให้ EIO กับบอร์ดนี้ (scan เจอแต่อ่านไม่ได้)
i2c = SoftI2C(sda=Pin(6), scl=Pin(7), freq=100000)

devs = i2c.scan()
ICM = 0x68 if 0x68 in devs else 0x69
LPS = 0x5C if 0x5C in devs else 0x5D

# ---- ICM20948 ----
i2c.writeto_mem(ICM, 0x7F, b'\x00')            # bank 0
print("ICM20948 WHO_AM_I = 0x%02X (ควรเป็น 0xEA)" % i2c.readfrom_mem(ICM, 0x00, 1)[0])
i2c.writeto_mem(ICM, 0x06, b'\x80'); time.sleep_ms(300)   # reset
i2c.writeto_mem(ICM, 0x06, b'\x01'); time.sleep_ms(50)    # wake, auto clock
i2c.writeto_mem(ICM, 0x0F, b'\x02')            # bypass -> เห็น AK09916 ที่ 0x0C
time.sleep_ms(10)
mag_ok = 0x0C in i2c.scan()
if mag_ok:
    print("AK09916 WIA2 = 0x%02X (ควรเป็น 0x09)" % i2c.readfrom_mem(0x0C, 0x01, 1)[0])
    i2c.writeto_mem(0x0C, 0x31, b'\x08')       # continuous 100 Hz

# ---- LPS22HB ----
print("LPS22HB WHO_AM_I = 0x%02X (ควรเป็น 0xB1)" % i2c.readfrom_mem(LPS, 0x0F, 1)[0])
i2c.writeto_mem(LPS, 0x10, b'\x32')            # 25 Hz, BDU
time.sleep_ms(100)

for _ in range(10):
    i2c.writeto_mem(ICM, 0x7F, b'\x00')
    ax, ay, az, gx, gy, gz, t = struct.unpack('>hhhhhhh', i2c.readfrom_mem(ICM, 0x2D, 14))
    line = "acc[g] %6.3f %6.3f %6.3f | gyr[dps] %7.2f %7.2f %7.2f | T_imu %.1fC" % (
        ax/16384, ay/16384, az/16384, gx/131, gy/131, gz/131, t/333.87 + 21)
    if mag_ok:
        m = i2c.readfrom_mem(0x0C, 0x11, 8)    # อ่านถึง ST2 เพื่อ clear data-ready
        mx, my, mz = struct.unpack('<hhh', m[:6])
        line += " | mag[uT] %6.1f %6.1f %6.1f" % (mx*0.15, my*0.15, mz*0.15)
    p = i2c.readfrom_mem(LPS, 0x28, 5)
    press = ((p[2] << 16 | p[1] << 8 | p[0]) - (1 << 24 if p[2] & 0x80 else 0)) / 4096
    temp = struct.unpack('<h', p[3:5])[0] / 100
    line += " | %.2f hPa %.2fC" % (press, temp)
    print(line)
    time.sleep_ms(300)
