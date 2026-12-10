# รันบน Pico (ส่งผ่าน raw REPL โดย imu_node.py) — พิมพ์ข้อมูลดิบต่อเนื่อง ~50 Hz
# รูปแบบ: D,ms,ax,ay,az,gx,gy,gz,mx,my,mz,hPa
from machine import SoftI2C, Pin
import time, struct

i2c = SoftI2C(sda=Pin(6), scl=Pin(7), freq=400000)
ICM, MAG, LPS = 0x68, 0x0C, 0x5C

i2c.writeto_mem(ICM, 0x7F, b'\x00')
i2c.writeto_mem(ICM, 0x06, b'\x80'); time.sleep_ms(300)
i2c.writeto_mem(ICM, 0x06, b'\x01'); time.sleep_ms(50)
i2c.writeto_mem(ICM, 0x0F, b'\x02')            # bypass -> AK09916
time.sleep_ms(10)
i2c.writeto_mem(MAG, 0x31, b'\x08')            # mag 100 Hz continuous
i2c.writeto_mem(LPS, 0x10, b'\x32')            # baro 25 Hz, BDU
print("READY")

mag = (0, 0, 0)
hpa = 0.0
n = 0
period = 20                                    # ms -> 50 Hz
nxt = time.ticks_ms()
while True:
    ax, ay, az, gx, gy, gz = struct.unpack('>hhhhhh', i2c.readfrom_mem(ICM, 0x2D, 12))
    if i2c.readfrom_mem(MAG, 0x10, 1)[0] & 1:  # ST1 data ready -> อ่านจนถึง ST2 เพื่อ clear
        mag = struct.unpack('<hhh', i2c.readfrom_mem(MAG, 0x11, 8)[:6])
    if n % 2 == 0:
        p = i2c.readfrom_mem(LPS, 0x28, 3)
        v = p[2] << 16 | p[1] << 8 | p[0]
        hpa = v / 4096
    n += 1
    print("D,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%.2f" % (
        time.ticks_ms(), ax, ay, az, gx, gy, gz, mag[0], mag[1], mag[2], hpa))
    nxt = time.ticks_add(nxt, period)
    d = time.ticks_diff(nxt, time.ticks_ms())
    if d > 0:
        time.sleep_ms(d)
