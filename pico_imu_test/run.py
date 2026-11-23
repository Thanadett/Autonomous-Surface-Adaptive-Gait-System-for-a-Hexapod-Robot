import serial, sys, time
s = serial.Serial('/dev/ttyACM0', 115200, timeout=1)
s.write(b'\x03\x03'); time.sleep(.3); s.write(b'\x01'); time.sleep(.3); s.read_all()
s.write(open(sys.argv[1],'rb').read()); s.write(b'\x04')
buf=b''; end=time.time()+25
while time.time()<end:
    buf+=s.read(4096)
    if buf.count(b'\x04')>=2: break
print(buf.decode(errors='replace'))
s.write(b'\x02')
