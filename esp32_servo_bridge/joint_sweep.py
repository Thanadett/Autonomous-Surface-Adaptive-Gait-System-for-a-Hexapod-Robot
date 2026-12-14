#!/usr/bin/env python3
"""Wiggle every joint once, one at a time, in calibration.yaml order.

For each joint: center_us -> center_us + delta (clipped to [min_us, max_us])
-> center_us, then a pause. The joint name and channel are printed first, so a
joint that does not move points at its channel.

    python3 joint_sweep.py [--port /dev/ttyUSB0] [--delta 100] [--only 3,7] [--board-baud 9600]

Works on the ESP32 bridge (/dev/ttyUSB0) or the board's own USB (/dev/ttyACM0).
Robot on a stand. The first move of each joint goes to its center_us (URDF zero
pose) over 500 ms; if the servo was elsewhere it moves there first. Do not run
it while real.launch.py holds the port.
"""
import argparse
import os
import termios
import time
import tty

import yaml

DEFAULT_CAL = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "ros2_ws", "src", "hexapod_hardware", "config", "calibration.yaml")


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


def send(fd: int, channel: int, pulse: int, ms: int) -> None:
    os.write(fd, f"#{channel}P{pulse}T{ms}\r\n".encode())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--calibration", default=DEFAULT_CAL)
    parser.add_argument("--delta", type=int, default=100, help="wiggle size (us); 100 us ~ 9 deg")
    parser.add_argument("--only", default="", help="comma-separated channels to test (default: all)")
    parser.add_argument("--board-baud", type=int, default=115200,
                        help="ESP32 bridge only: board-side baud (RTrobot manual: TTL default 9600)")
    args = parser.parse_args()

    with open(args.calibration) as f:
        joints = yaml.safe_load(f)["joints"]
    only = {int(c) for c in args.only.split(",") if c.strip()}

    fd = open_port(args.port)
    try:
        if "ttyUSB" in args.port or "CP2102" in args.port:
            os.write(fd, f"~B{args.board_baud}\n".encode())  # ESP32 bridge: board-side baud
            time.sleep(0.3)
        for i, (name, cal) in enumerate(joints.items(), start=1):
            ch = int(cal["channel"])
            if only and ch not in only:
                continue
            center = int(cal["center_us"])
            hi = max(int(cal["min_us"]), min(int(cal["max_us"]), center + args.delta))
            print(f"{i:2d}/18  ch{ch:<2d} {name}  {center} -> {hi} -> {center} us", flush=True)
            send(fd, ch, center, 500)
            time.sleep(0.7)
            send(fd, ch, hi, 300)
            time.sleep(0.6)
            send(fd, ch, center, 300)
            time.sleep(1.5)
    finally:
        os.close(fd)
    print("done")


if __name__ == "__main__":
    main()
