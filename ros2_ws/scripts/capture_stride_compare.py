#!/usr/bin/env python3
"""Photos of a Tripod step, for comparing gait configurations (19 Dec 2026).

    bash scripts/capture_stride_compare.sh     # both configurations, then the side-by-side figures

Against a running sim.launch.py: walks past a fixed camera at each speed, records its frames with
the joint angles, and keeps the two frames in which the coxae are turned furthest each way.
Writes <out>/<tag>_<speed>_<view>_{a,b}.png and <tag>.json (coxa swing, speed, drift).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys

import numpy as np
import rclpy
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image, JointState

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_figures as cf  # noqa: E402
from capture_ispair_fig1 import NOMINAL, SHADOW_LIGHT  # noqa: E402
from hexapod_evaluation import scenario as scn  # noqa: E402
from hexapod_evaluation.e2_runner import JOINTS, TrialRecorder, wait_for_description  # noqa: E402
from hexapod_kinematics import WholeBodyModel  # noqa: E402

VIEWS = {"top": ((0.0, -0.02, 1.35), 42), "side": ((0.15, -1.15, 0.22), 42)}
SPEEDS = {"100": 0.10, "30": 0.03}
# coxae in the order of JOINTS; the sign makes "foot forward" positive on both sides
COXAE = [i for i, name in enumerate(JOINTS) if name.endswith("_coxa_joint")]
SIGN = np.array([-1.0 if "left" in JOINTS[i] else 1.0 for i in COXAE])
TRIPOD_A = np.array([1.0 if any(k in JOINTS[i] for k in ("front_left", "rear_left", "middle_right")) else -1.0
                     for i in COXAE])


def stamp(message) -> float:
    return message.header.stamp.sec + message.header.stamp.nanosec * 1e-9


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tag", required=True)
    parser.add_argument("--cycles", type=float, nargs=2, required=True, help="Tripod cycle (s) at 100 % and at 30 % speed")
    parser.add_argument("--out", default="results/figures_stride")
    args = parser.parse_args()
    os.makedirs(args.out, exist_ok=True)
    bridge = subprocess.Popen(["ros2", "run", "ros_gz_bridge", "parameter_bridge",
                               f"{cf.CAM_TOPIC}@sensor_msgs/msg/Image[gz.msgs.Image"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    rclpy.init()
    result = {}
    try:
        boot = rclpy.create_node("stride_boot")
        xml = wait_for_description(boot)
        boot.destroy_node()
        if xml is None:
            print("no /robot_description")
            return 1
        model = WholeBodyModel.from_urdf(xml)
        node = TrialRecorder(model, {j.name: j.axis for j in model.joints if j.name in JOINTS})
        node.spin_sim(600.0, every=lambda: node.send(0.0),
                      stop=lambda: node.pose is not None and node.loco is not None, wall_limit=180.0)
        if node.pose is None or node.loco is None:
            print("stack not running")
            return 1
        c = cf.Capture(node, args.out, lambda text: print(text, flush=True))
        joints: list = []
        node.create_subscription(JointState, "/joint_states", lambda m: joints.append(
            (stamp(m), [m.position[m.name.index(JOINTS[i])] for i in COXAE])), 50)
        scn.gz_create(cf.WORLD, cf.FLOOR_SDF)
        scn.gz_create(cf.WORLD, SHADOW_LIGHT)
        c.posture(NOMINAL, "tripod")
        c.spin(2.0)
        stand_z = node.pose[1][2]
        for (label, speed), cycle in zip(SPEEDS.items(), args.cycles):
            c.speed = 0.0
            c.place((cf.START[0], cf.START[1], 0.0), 0.0, NOMINAL[0], stand_z, *cf.START)
            c.speed = speed
            c.spin(6.0)                       # reach the steady gait
            t0, p0 = node.pose[0], tuple(node.pose[1])
            joints.clear()
            c.spin(2.0 * cycle)
            t1, p1 = node.pose[0], tuple(node.pose[1])
            walk = np.degrees(np.array([q for _, q in joints]))
            swing = np.ptp(walk, axis=0)
            result[label] = {"speed_cmd_mm_s": speed * 1000, "speed_mm_s": (p1[0] - p0[0]) / (t1 - t0) * 1000,
                             "drift_mm": (p1[1] - p0[1]) * 1000,
                             "coxa_swing_deg": {JOINTS[i][:-11]: round(float(s), 1) for i, s in zip(COXAE, swing)}}
            print(label, json.dumps(result[label]), flush=True)
            for view, (offset, fov) in VIEWS.items():
                # camera ahead of the robot by half of what it will walk while recording
                ahead = speed * (cycle * 1.2 + 1.5) / 2
                p = node.pose[1]
                c.shots += 1
                name = f"stride_cam_{c.shots}"
                target = (p[0] + ahead, cf.START[1], p[2] - 0.03)
                pos = (target[0] + offset[0], target[1] + offset[1], target[2] + offset[2])
                sdf = cf.camera_sdf(name, pos, target, math.radians(fov), 1280, 960)
                scn.gz_create(cf.WORLD, sdf.replace("<update_rate>4<", "<update_rate>15<"))
                c.frames.clear()
                joints.clear()
                c.spin(cycle * 1.2 + 1.5)
                frames, times = c.frames[6:], np.array([t for t, _ in joints])   # first frames can be black
                angle = np.array([q for _, q in joints]) * SIGN * TRIPOD_A
                if len(frames) < 10:
                    print(f"{label} {view}: only {len(frames)} frames")
                    return 1
                # + : front-left / rear-left / middle-right forward, the other three back
                reach = [float(angle[np.argmin(np.abs(times - stamp(f)))].sum()) for f in frames]
                for end, k in (("a", int(np.argmax(reach))), ("b", int(np.argmin(reach)))):
                    msg = frames[k]
                    image = np.frombuffer(bytes(msg.data), np.uint8).reshape(msg.height, msg.step)[:, :msg.width * 3]
                    image = image.reshape(msg.height, msg.width, 3)
                    cf.write_png(os.path.join(args.out, f"{args.tag}_{label}_{view}_{end}.png"), np.ascontiguousarray(image))
                print(f"{label} {view}: {len(frames)} frames, saved the two extremes", flush=True)
                c.frames.clear()
                scn.gz_remove(cf.WORLD, name)
        with open(os.path.join(args.out, args.tag + ".json"), "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=1)
        return 0
    finally:
        rclpy.try_shutdown()
        try:
            os.killpg(bridge.pid, 15)
        except ProcessLookupError:
            pass


if __name__ == "__main__":
    sys.exit(main())
