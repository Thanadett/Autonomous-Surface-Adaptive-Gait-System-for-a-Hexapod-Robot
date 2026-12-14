#!/usr/bin/env python3
"""Find which kind of command line the servo board's TTL port accepts.

baud_scan.py showed that short one-channel lines work at 115200, but the ROS
plugin sends one 18-channel line at start-up and then T20 lines at 50 Hz. Each
test below wiggles ch3 (front_left_coxa) ONCE; note which tests moved it.

  1  one channel per line (same as baud_scan)            -> control
  2  two channels in one line: ch3 and ch7 together      -> ch3 AND ch7 wiggle
  3  all 18 channels in one line (like the start-up line) -> ch3 wiggles,
     every other servo goes to / stays at 1500 us
  4  50 Hz stream of T20 lines, ch3 only (like walking)   -> ch3 sweeps slowly

    python3 line_test.py [--port /dev/ttyUSB0] [--delta 100]

Robot on a stand. Test 3 sends 1500 us to all 18 channels (the same pulses the
plugin's start-up line sends when every center_us is 1500). Do not run it while
real.launch.py holds the port.
"""
import argparse
import os
import termios
import time
import tty

CHANNELS = range(1, 19)


def open_port(device: str) -> int:
    fd = os.open(device, os.O_RDWR | os.O_NOCTTY)
    tty.setraw(fd)
    attrs = termios.tcgetattr(fd)
    attrs[4] = attrs[5] = termios.B115200
    attrs[2] |= termios.CLOCAL | termios.CREAD
    attrs[2] &= ~termios.CRTSCTS
    termios.tcsetattr(fd, termios.TCSANOW, attrs)
    termios.tcflush(fd, termios.TCIOFLUSH)
    return fd


def send(fd: int, line: str) -> None:
    os.write(fd, (line + "\r\n").encode())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--delta", type=int, default=100, help="wiggle size (us); 100 us ~ 9 deg")
    args = parser.parse_args()
    hi = 1500 + args.delta

    fd = open_port(args.port)
    try:
        send(fd, "~B115200")  # board side back to the default, in case a scan left it elsewhere
        time.sleep(0.3)

        print("test 1: one channel per line (ch3)", flush=True)
        send(fd, f"#3P{hi}T300")
        time.sleep(0.8)
        send(fd, "#3P1500T300")
        time.sleep(3.0)

        print("test 2: ch3 + ch7 in one line", flush=True)
        send(fd, f"#3P{hi}#7P{hi}T300")
        time.sleep(0.8)
        send(fd, "#3P1500#7P1500T300")
        time.sleep(3.0)

        print("test 3: all 18 channels in one line", flush=True)
        full = lambda p3: "".join(f"#{c}P{p3 if c == 3 else 1500}" for c in CHANNELS) + "T300"
        print(f"         ({len(full(hi)) + 2} bytes)", flush=True)
        send(fd, full(hi))
        time.sleep(0.8)
        send(fd, full(1500))
        time.sleep(3.0)

        print("test 4: 50 Hz T20 stream, ch3 only", flush=True)
        steps = 50
        for k in list(range(steps + 1)) + list(range(steps, -1, -1)):
            send(fd, f"#3P{1500 + args.delta * k // steps}T20")
            time.sleep(0.02)
    finally:
        os.close(fd)
    print("done: report which tests (1-4) moved the servo")


if __name__ == "__main__":
    main()
