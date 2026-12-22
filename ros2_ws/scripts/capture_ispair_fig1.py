#!/usr/bin/env python3
"""Gazebo panels (b)-(d) of IS-PAIR 2027 Fig. 1, against a running sim.launch.py.

    bash scripts/capture_ispair_fig1.sh        # starts both worlds in turn, runs this, cleans up

  --scene robot     (world flat_world)          (b) robot standing, 3/4 front view, plain floor
  --scene ramp      (world lab_arena_ramp25)    (c) walking up the 25 deg plywood ramp, side view
  --scene surfaces  (world lab_arena_ramp25)    (d) robot on the tile lane, concrete/tile/mat/sand

Reuses capture_figures.Capture (static camera model -> /fig_cam/image -> PNG).
Output: results/figures_ispair/fig1_<scene>_<view>.png
"""
from __future__ import annotations

import argparse
import math
import os
import subprocess
import sys

import rclpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_figures as cf  # noqa: E402
from hexapod_evaluation import scenario as scn  # noqa: E402
from hexapod_evaluation.e2_runner import JOINTS, TrialRecorder, teleport, wait_for_description  # noqa: E402
from hexapod_kinematics import WholeBodyModel  # noqa: E402

NOMINAL = (0.100, 0.020)
# lab_arena geometry (make_lab_world.py): START_X -3.0, lanes 1.2 m apart, ramp starts 0.5 m after the start line
START_X, RAMP_X0, RAMP_DEG, RAMP_LEN = -3.0, -2.5, 25.0, 2.0   # lab_arena_ramp25.sdf: --ramp-deg 25 --ramp-length 2
LANE_Y = {"concrete": -3.6, "tile": -2.4, "mat": -1.2, "sand": 0.0, "plywood_ramp": 1.2}


# flat_world's sun casts no shadows: a soft key light that does, so the robot stands on the floor
SHADOW_LIGHT = ("<?xml version='1.0'?><sdf version='1.10'><light name='fig_key' type='directional'>"
                "<cast_shadows>true</cast_shadows><pose>0 0 5 0 0 0</pose>"
                "<diffuse>0.45 0.45 0.45 1</diffuse><specular>0.1 0.1 0.1 1</specular>"
                "<direction>-0.35 0.45 -1</direction></light></sdf>")


def orbit(dist: float, azimuth_deg: float, elev_deg: float):
    """Camera offset at dist, azimuth from +x (robot forward) towards -y, elevation above the horizon."""
    a, e = math.radians(azimuth_deg), math.radians(elev_deg)
    return (dist * math.cos(e) * math.cos(a), -dist * math.cos(e) * math.sin(a), dist * math.sin(e))


VIEWS = {
    "robot": {
        "34_az35_el25": (orbit(1.45, 35, 25), 40, (0, 0, -0.05)),
        "34_az25_el25": (orbit(1.45, 25, 25), 40, (0, 0, -0.05)),
        "34_az35_el25_left": (orbit(1.45, -35, 25), 40, (0, 0, -0.05)),
    },
    "robot_arena": {   # (b) alternative: lab_arena has shadows; plain concrete past the lane ends
        "34_az35_el25": (orbit(1.45, 35, 25), 40, (0, 0, -0.05)),
        "34_az25_el25": (orbit(1.45, 25, 25), 40, (0, 0, -0.05)),
    },
    "ramp": {   # perpendicular to the walking direction, from -y; robot at mid-ramp (offsets from its base)
        "side_full": ((0.05, -3.5, 0.0), 45, (0.05, 0, -0.12)),    # whole 2 m ramp
        "side": ((0.0, -2.0, 0.0), 45, (0.0, 0, -0.08)),
        "side_close": ((0.0, -1.3, 0.0), 45, (0.0, 0, -0.05)),
    },
    "surfaces": {   # from outside the south wall (y = -4.8, 0.5 m high), across concrete/tile/mat/sand
        "across_el35": ((0.3, -3.8, 3.2), 50, (0.3, 0.8, 0.0)),
        "across_el40": ((0.3, -3.6, 3.5), 50, (0.3, 0.8, 0.0)),
    },
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--scene", choices=list(VIEWS), required=True)
    parser.add_argument("--world", default=None, help="gz world name (default from scene)")
    parser.add_argument("--gait", default="wave")
    parser.add_argument("--lane", default="tile", choices=["concrete", "tile", "mat"], help="surfaces scene")
    parser.add_argument("--out", default="results/figures_ispair")
    args = parser.parse_args()
    cf.WORLD = args.world or ("flat_world" if args.scene == "robot" else "lab_arena")  # lab_arena_ramp25.sdf keeps the world name
    os.makedirs(args.out, exist_ok=True)
    log = lambda text: print(text, flush=True)  # noqa: E731
    bridge = subprocess.Popen(["ros2", "run", "ros_gz_bridge", "parameter_bridge",
                               f"{cf.CAM_TOPIC}@sensor_msgs/msg/Image[gz.msgs.Image"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    rclpy.init()
    try:
        boot = rclpy.create_node("fig1_boot")
        xml = wait_for_description(boot)
        boot.destroy_node()
        if xml is None:
            log("no /robot_description - is sim.launch.py running?")
            return 1
        model = WholeBodyModel.from_urdf(xml)
        axes = {j.name: j.axis for j in model.joints if j.name in JOINTS}
        node = TrialRecorder(model, axes)
        node.spin_sim(600.0, every=lambda: node.send(0.0),
                      stop=lambda: node.pose is not None and node.loco is not None, wall_limit=180.0)
        if node.pose is None or node.loco is None:
            log("no ground-truth pose / locomotion_state - stack not running")
            return 1
        c = cf.Capture(node, args.out, log)
        c.posture(NOMINAL, args.gait)
        node.spin_sim(3.0, every=lambda: node.send(0.0))
        if args.scene == "robot":
            # stand height on the flat ground
            teleport(cf.WORLD, cf.MODEL, *cf.START, 0.14, 0.0)
            node.spin_sim(3.0, every=lambda: node.send(0.0))
            stand_z = node.pose[1][2]
            scn.gz_create(cf.WORLD, cf.FLOOR_SDF)
            scn.gz_create(cf.WORLD, SHADOW_LIGHT)
            c.place((cf.START[0], cf.START[1], 0.0), 0.0, NOMINAL[0], stand_z, *cf.START)
        elif args.scene == "ramp":
            node.set_posture(NOMINAL[0], NOMINAL[1], True)       # posture control on, as in S2
            # stand on the slope as in S2 (scenario.start_pose), then walk up to about mid-ramp.
            # (Starting on the flat does not work: the blind planner keeps the feet at floor level
            # and the front feet stall against the ramp toe, as in S6.)
            y = LANE_Y["plywood_ramp"]
            x = RAMP_X0 + (0.5 * RAMP_LEN - 0.25) * math.cos(math.radians(RAMP_DEG))   # 0.25 m below mid
            px, py, pz, qx, qy, qz, qw = scn.start_pose((RAMP_X0, y, 0.0), RAMP_DEG, NOMINAL[0] + 0.01, x, y, 0.0)
            teleport(cf.WORLD, cf.MODEL, px, py, pz, 0.0, (qx, qy, qz, qw))
            c.spin(2.5)
            c.speed = 0.025
            mid = RAMP_X0 + 0.5 * RAMP_LEN * math.cos(math.radians(RAMP_DEG))
            node.spin_sim(30.0, every=lambda: node.send(c.speed), stop=lambda: node.pose[1][0] >= mid)
            log(f"base at x = {node.pose[1][0]:.3f} (ramp {RAMP_X0} .. {RAMP_X0 + RAMP_LEN * math.cos(math.radians(RAMP_DEG)):.3f})")
        elif args.scene == "robot_arena":
            teleport(cf.WORLD, cf.MODEL, 1.8, -3.0, 0.15, 0.0)
            c.spin(3.0)
        else:
            y = LANE_Y[args.lane]
            x = START_X + 0.6
            teleport(cf.WORLD, cf.MODEL, x, y, 0.15, 0.0)
            c.spin(3.0)
        tag = f"fig1_{args.scene}" + (f"_{args.lane}" if args.scene == "surfaces" else "")
        cf.shots(c, tag, VIEWS[args.scene])
        return 0
    finally:
        rclpy.try_shutdown()
        try:
            os.killpg(bridge.pid, 15)
        except ProcessLookupError:
            pass


if __name__ == "__main__":
    sys.exit(main())
