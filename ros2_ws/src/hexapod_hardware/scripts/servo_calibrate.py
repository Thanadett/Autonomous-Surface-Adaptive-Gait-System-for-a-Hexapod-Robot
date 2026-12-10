#!/usr/bin/env python3
"""Interactive servo calibration for the 24-channel servo board -> calibration.yaml.

Talks to the board directly over UART (no ROS graph needed). For every joint it
records the board channel, the pulse that puts the joint at the URDF zero pose
(coxa pointing radially out, femur horizontal, tibia straight down), the
direction sign and a safe pulse range. HexapodSystem refuses to start until all
18 joints are in the file.

Put the robot on a stand (feet off the ground) before moving anything.

    ros2 run hexapod_hardware servo_calibrate.py --port /dev/ttyUSB0
    (or: python3 servo_calibrate.py --port /dev/ttyUSB0 --file path/to/calibration.yaml)

Type `help` at the prompt for the commands.
"""
from __future__ import annotations

import argparse
import math
import os
import sys
import time

import serial
import yaml

LEGS = ("front_left", "middle_left", "rear_left", "front_right", "middle_right", "rear_right")
JOINTS = [f"{leg}_{seg}_joint" for leg in LEGS for seg in ("coxa", "femur", "tibia")]
DEFAULT_US_PER_RAD = 2000.0 / math.pi   # 180 deg servo over 500..2500 us
ABS_MIN_US, ABS_MAX_US = 500, 2500

HELP = """
commands (current joint shown in the prompt):
  list                 all joints and their calibration
  j <n|name>           select joint by index (0-17) or name
  ch <n>               set the board channel of the current joint
  c                    move the current joint to its center pulse
  +N / -N              shift the center by N us and move there (e.g. +10, -5)
  t <deg>              move to <deg> URDF degrees from zero (checks direction)
  dir                  flip the direction sign
  min <us> / max <us>  set the allowed pulse range of the current joint
  raw <ch> <us>        send a raw pulse to any channel (no calibration applied)
  all                  move every calibrated joint to its center (2 s)
  time <ms>            move time used for single moves (default 500)
  save                 write the file
  q                    quit (asks to save if there are unsaved changes)

direction: after `t 10`, the joint should turn the same way as +10 deg in RViz
(ros2 launch hexapod_description display.launch.py, joint_state_publisher_gui).
Femur +: knee goes up. Mind front_right_tibia_link, whose frame is rotated
180 deg about X in the CAD export (see hexapod_description/urdf/feet.xacro).
"""


def default_file() -> str | None:
    try:
        from ament_index_python.packages import get_package_share_directory
    except ImportError:
        return None
    try:
        share = get_package_share_directory("hexapod_hardware")
    except Exception:
        return None
    # With colcon --symlink-install this resolves into the source tree.
    return os.path.realpath(os.path.join(share, "config", "calibration.yaml"))


class Board:
    def __init__(self, port: str, baud: int) -> None:
        self.ser = serial.Serial(port, baud, timeout=0.1)
        time.sleep(0.1)

    def send(self, moves: dict[int, int], time_ms: int) -> None:
        line = "".join(f"#{ch}P{int(us)}" for ch, us in moves.items()) + f"T{int(time_ms)}\r\n"
        self.ser.write(line.encode("ascii"))
        print(f"  -> {line.strip()}")


class Calibrator:
    def __init__(self, board: Board, path: str, us_per_rad: float | None) -> None:
        self.board = board
        self.path = path
        self.data = {"board": {"us_per_rad": DEFAULT_US_PER_RAD}, "joints": {}}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                loaded = yaml.safe_load(f) or {}
            self.data["board"].update(loaded.get("board") or {})
            self.data["joints"].update(loaded.get("joints") or {})
        if us_per_rad:
            self.data["board"]["us_per_rad"] = us_per_rad
        self.index = 0
        self.move_ms = 500
        self.dirty = False

    @property
    def name(self) -> str:
        return JOINTS[self.index]

    @property
    def joint(self) -> dict:
        return self.data["joints"].setdefault(
            self.name, {"channel": None, "center_us": 1500, "direction": 1,
                        "min_us": ABS_MIN_US, "max_us": ABS_MAX_US})

    def clamp(self, us: float) -> int:
        j = self.joint
        return int(round(min(max(us, j["min_us"]), j["max_us"])))

    def move(self, us: float) -> None:
        if self.joint.get("channel") is None:
            print("  set the channel first: ch <n>")
            return
        self.board.send({self.joint["channel"]: self.clamp(us)}, self.move_ms)

    def describe(self, name: str) -> str:
        j = self.data["joints"].get(name)
        if not j:
            return "not calibrated"
        return (f"ch {j.get('channel')}, center {j.get('center_us')} us, dir {j.get('direction'):+d}, "
                f"range {j.get('min_us')}..{j.get('max_us')} us")

    def handle(self, line: str) -> bool:
        parts = line.split()
        if not parts:
            return True
        cmd, args = parts[0].lower(), parts[1:]
        try:
            if cmd in ("q", "quit", "exit"):
                if self.dirty and input("  unsaved changes - save? [y/N] ").strip().lower() == "y":
                    self.save()
                return False
            if cmd in ("help", "h", "?"):
                print(HELP)
            elif cmd == "list":
                for i, name in enumerate(JOINTS):
                    print(f"  {i:2d} {name:26s} {self.describe(name)}")
            elif cmd == "j":
                target = args[0]
                self.index = int(target) if target.isdigit() else JOINTS.index(target)
                print(f"  {self.name}: {self.describe(self.name)}")
            elif cmd == "ch":
                channel = int(args[0])
                for other, j in self.data["joints"].items():
                    if other != self.name and j.get("channel") == channel:
                        print(f"  channel {channel} is already used by {other}")
                        return True
                self.joint["channel"] = channel
                self.dirty = True
            elif cmd == "c":
                self.move(self.joint["center_us"])
            elif cmd[0] in "+-" and cmd[1:].isdigit():
                self.joint["center_us"] = self.clamp(self.joint["center_us"] + int(cmd))
                self.dirty = True
                self.move(self.joint["center_us"])
                print(f"  center {self.joint['center_us']} us")
            elif cmd == "t":
                rad = math.radians(float(args[0]))
                us = self.joint["center_us"] + self.joint["direction"] * rad * self.data["board"]["us_per_rad"]
                self.move(us)
            elif cmd == "dir":
                self.joint["direction"] = -self.joint["direction"]
                self.dirty = True
                print(f"  direction {self.joint['direction']:+d}")
            elif cmd in ("min", "max"):
                value = int(args[0])
                if not ABS_MIN_US <= value <= ABS_MAX_US:
                    print(f"  must be within {ABS_MIN_US}..{ABS_MAX_US}")
                    return True
                self.joint[f"{cmd}_us"] = value
                self.dirty = True
            elif cmd == "raw":
                ch, us = int(args[0]), int(args[1])
                if not ABS_MIN_US <= us <= ABS_MAX_US:
                    print(f"  must be within {ABS_MIN_US}..{ABS_MAX_US}")
                    return True
                self.board.send({ch: us}, self.move_ms)
            elif cmd == "all":
                moves = {j["channel"]: int(j["center_us"]) for j in self.data["joints"].values()
                         if j.get("channel") is not None}
                if moves:
                    self.board.send(moves, 2000)
            elif cmd == "time":
                self.move_ms = max(0, int(args[0]))
            elif cmd == "save":
                self.save()
            else:
                print("  unknown command - type help")
        except (IndexError, ValueError) as error:
            print(f"  bad arguments ({error}) - type help")
        return True

    def save(self) -> None:
        missing = [n for n in JOINTS if self.data["joints"].get(n, {}).get("channel") is None]
        ordered = {n: self.data["joints"][n] for n in JOINTS
                   if self.data["joints"].get(n, {}).get("channel") is not None}
        header = (
            "# Servo calibration for hexapod_hardware/HexapodSystem, written by servo_calibrate.py.\n"
            "# center_us = pulse at the URDF zero pose; direction = sign of d(pulse)/d(angle);\n"
            "# the plugin never commands outside [min_us, max_us].\n")
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(header)
            yaml.safe_dump({"board": self.data["board"], "joints": ordered}, f, sort_keys=False)
        self.dirty = False
        print(f"  saved {self.path}" + (f" ({len(missing)} joints still without a channel)" if missing else ""))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--file", default=None, help="calibration.yaml to read and write")
    parser.add_argument("--us-per-rad", type=float, default=None,
                        help=f"pulse per radian (default {DEFAULT_US_PER_RAD:.2f} = 180 deg over 2000 us)")
    args = parser.parse_args()

    path = args.file or default_file()
    if not path:
        sys.exit("cannot find hexapod_hardware's share directory - pass --file")
    print(f"calibration file: {path}")
    board = Board(args.port, args.baud)
    calibrator = Calibrator(board, path, args.us_per_rad)
    print(HELP)
    while True:
        try:
            line = input(f"[{calibrator.index}] {calibrator.name}> ")
        except (EOFError, KeyboardInterrupt):
            print()
            line = "q"
        if not calibrator.handle(line):
            break


if __name__ == "__main__":
    main()
