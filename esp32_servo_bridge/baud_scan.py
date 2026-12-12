#!/usr/bin/env python3
"""Find the servo board's TTL baud through esp32_servo_bridge.

For attempt k (1..N) the bridge switches the board side to BAUDS[k-1] and
wiggles one servo k times (center -> center+delta -> center). Count the wiggles
you see: that number is the baud that works. Nothing else is sent.

    python3 baud_scan.py [--port /dev/ttyUSB0] [--channel 3] [--delta 100]

Put the robot on a stand first; the chosen servo must be free to turn ~9 deg.
Do not run it while real.launch.py holds the port.
"""
import argparse
import os
import termios
import time
import tty

BAUDS = (115200, 9600, 57600, 38400, 19200, 4800)  # RTrobot manual: TTL default 9600


def open_port(device: str) -> int:
    fd = os.open(device, os.O_RDWR | os.O_NOCTTY)
    tty.setraw(fd)
    attrs = termios.tcgetattr(fd)
    attrs[4] = attrs[5] = termios.B115200  # host side; the bridge sets the board side
    attrs[2] |= termios.CLOCAL | termios.CREAD
    termios.tcsetattr(fd, termios.TCSANOW, attrs)
    termios.tcflush(fd, termios.TCIOFLUSH)
    return fd


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--channel", type=int, default=3, help="board channel (3 = front_left_coxa)")
    parser.add_argument("--center", type=int, default=1500, help="pulse at rest (us)")
    parser.add_argument("--delta", type=int, default=100, help="wiggle size (us); 100 us ~ 9 deg")
    args = parser.parse_args()

    fd = open_port(args.port)
    try:
        for attempt, baud in enumerate(BAUDS, start=1):
            os.write(fd, f"~B{baud}\n".encode())
            time.sleep(0.2)
            print(f"attempt {attempt}: {baud} baud -> {attempt} wiggle(s)", flush=True)
            for _ in range(attempt):
                os.write(fd, f"#{args.channel}P{args.center + args.delta}T300\r\n".encode())
                time.sleep(0.6)
                os.write(fd, f"#{args.channel}P{args.center}T300\r\n".encode())
                time.sleep(0.6)
            time.sleep(3.0)
        os.write(fd, b"~B115200\n")
    finally:
        os.close(fd)
    print("done: the number of wiggles you saw = the attempt whose baud works")


if __name__ == "__main__":
    main()
