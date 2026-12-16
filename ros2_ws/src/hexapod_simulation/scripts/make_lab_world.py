#!/usr/bin/env python3
"""Generate worlds/lab_arena.sdf: a test arena modelled on the lab surfaces of the hardware plan.

    python3 src/hexapod_simulation/scripts/make_lab_world.py            # writes worlds/lab_arena.sdf
    python3 src/hexapod_simulation/scripts/make_lab_world.py --ramp-deg 20

The arena replaces the hand-built training course (carried over from 49x_Hexapod_test) for
manual tests, demos and figures. Experiments (E1-E5, S-series) keep flat_world.sdf + one
terrain piece per trial (hexapod_evaluation/scenario.py), so their physics stays comparable.

Seven parallel lanes along +x, 1.2 m apart, each with a start line at x = START_X and
distance marks every 0.5 m (the H1-H3 courses are 2 m on the flat, 1 m along a ramp):

  lane  surface (H3)                     model here                              mu (kinetic, mid)
  1     concrete                         the arena floor                         0.65
  2     glazed tile                      5 mm slab, 300 mm tiles with grout     0.50
  3     yoga mat, 1 then 2 layers        6 mm / 12 mm slabs                      0.75
  4     sand (approximation only)        low-mu slab + 3-12 mm random bumps      0.45
  5     plywood ramp up / down           approach, ramp, 0.6 m top, ramp        0.50
  6     mat-covered ramp up / down       as lane 5 with a mat surface           0.75
  7     obstacles (H8)                   0.2 m deep boxes, 10/20/30/40 mm        0.65
  +     transition strip (H3b)           concrete -> tile -> mat, on lane 1's far end

mu values are the middle of the estimates in the Gazebo plan (Claude Doc, 15 Dec 2026),
not measurements: replace them with H0 results. The rigid-contact engine (DART) cannot
sink into a mat or sand, so lanes 3 and 4 only approximate friction and geometry.
Static models only; the robot spawns with sim.launch.py world:=lab_arena.sdf
spawn_x:=<START_X> spawn_y:=<lane y> (lane y values: see LANES / the printed table).
"""
from __future__ import annotations

import argparse
import math
import os
import random

START_X = -3.0          # start line of every lane (m)
LANE_LENGTH = 3.5       # usable length (m)
LANE_WIDTH = 1.0
LANE_PITCH = 1.2
MU = {"concrete": 0.65, "tile": 0.50, "mat": 0.75, "sand": 0.45, "plywood": 0.50}
COLOUR = {
    "concrete": (0.56, 0.56, 0.54), "tile": (0.86, 0.85, 0.80), "grout": (0.55, 0.53, 0.50),
    "mat": (0.45, 0.30, 0.62), "mat2": (0.36, 0.22, 0.52), "sand": (0.82, 0.71, 0.50),
    "plywood": (0.76, 0.60, 0.40), "obstacle": (0.90, 0.45, 0.10), "mark": (0.96, 0.96, 0.96),
    "start": (0.15, 0.70, 0.30), "wall": (0.80, 0.82, 0.84), "label": (0.10, 0.10, 0.12),
}
LANES = ["concrete", "tile", "mat", "sand", "plywood_ramp", "mat_ramp", "obstacles"]


def lane_y(index: int) -> float:
    return (index - (len(LANES) - 1) / 2.0) * LANE_PITCH


def material(c) -> str:
    r, g, b = c
    return (f"<material><ambient>{r:.3f} {g:.3f} {b:.3f} 1</ambient><diffuse>{r:.3f} {g:.3f} {b:.3f} 1</diffuse>"
            f"<specular>0.05 0.05 0.05 1</specular></material>")


def box(name, size, pose, colour, mu=None, collide=True) -> str:
    sx, sy, sz = size
    x, y, z, rr, rp, ry = pose
    geo = f"<geometry><box><size>{sx:.4f} {sy:.4f} {sz:.4f}</size></box></geometry>"
    p = f"<pose>{x:.4f} {y:.4f} {z:.4f} {rr:.5f} {rp:.5f} {ry:.5f}</pose>"
    out = ""
    if collide:
        fr = (f"<surface><friction><ode><mu>{mu:g}</mu><mu2>{mu:g}</mu2></ode></friction></surface>"
              if mu is not None else "")
        out += f"<collision name='{name}_c'>{p}{geo}{fr}</collision>"
    out += f"<visual name='{name}_v'>{p}{geo}{material(colour)}</visual>"
    return out


def model(name, links: str) -> str:
    return f"<model name='{name}'><static>true</static><link name='link'>{links}</link></model>\n"


def marks(y: float, z: float, length: float) -> str:
    """Start line (green) and a white tick every 0.5 m on both lane edges (visual only)."""
    out = box(f"start_{y:+.1f}", (0.03, LANE_WIDTH, 0.001), (START_X, y, z + 0.0005, 0, 0, 0),
              COLOUR["start"], collide=False)
    d = 0.5
    while d <= length + 1e-6:
        for side in (-1, 1):
            out += box(f"tick_{y:+.1f}_{d:.1f}_{side}", (0.02, 0.10, 0.001),
                       (START_X + d, y + side * (LANE_WIDTH / 2 - 0.05), z + 0.0005, 0, 0, 0),
                       COLOUR["mark"], collide=False)
        d += 0.5
    return out


def slab(name, x0, length, y, thickness, colour, mu) -> str:
    return box(name, (length, LANE_WIDTH, thickness), (x0 + length / 2, y, thickness / 2, 0, 0, 0), colour, mu)


def tile_lane(y: float) -> str:
    t = 0.005
    out = slab("tile_slab", START_X - 0.3, LANE_LENGTH + 0.3, y, t, COLOUR["tile"], MU["tile"])
    x = START_X - 0.3
    while x < START_X + LANE_LENGTH:          # grout lines every 300 mm (visual only)
        out += box(f"grout_x_{x:.2f}", (0.004, LANE_WIDTH, 0.0004), (x, y, t + 0.0002, 0, 0, 0),
                   COLOUR["grout"], collide=False)
        x += 0.3
    for k in range(-1, 2):
        out += box(f"grout_y_{k}", (LANE_LENGTH + 0.3, 0.004, 0.0004),
                   (START_X - 0.3 + (LANE_LENGTH + 0.3) / 2, y + k * 0.3, t + 0.0002, 0, 0, 0),
                   COLOUR["grout"], collide=False)
    return out


def mat_lane(y: float) -> str:
    half = LANE_LENGTH / 2
    return (slab("mat_1", START_X - 0.3, half + 0.3, y, 0.006, COLOUR["mat"], MU["mat"])
            + slab("mat_2", START_X + half, half, y, 0.012, COLOUR["mat2"], MU["mat"]))


def sand_lane(y: float, seed: int) -> str:
    """Sand cannot be simulated with rigid contact; this is a low-friction bed with random
    ripples (3-12 mm high, 80-200 mm long) so a depth camera sees an uneven surface."""
    rng = random.Random(seed)
    t = 0.010
    out = slab("sand_bed", START_X - 0.3, LANE_LENGTH + 0.3, y, t, COLOUR["sand"], MU["sand"])
    x = START_X + 0.3
    k = 0
    while x < START_X + LANE_LENGTH - 0.2:
        h = rng.uniform(0.003, 0.012)
        length = rng.uniform(0.08, 0.20)
        width = rng.uniform(0.25, 0.6)
        dy = rng.uniform(-(LANE_WIDTH - width) / 2, (LANE_WIDTH - width) / 2)
        yaw = rng.uniform(-0.4, 0.4)
        out += box(f"ripple_{k}", (length, width, h), (x, y + dy, t + h / 2, 0, 0, yaw), COLOUR["sand"], MU["sand"])
        x += rng.uniform(0.15, 0.35)
        k += 1
    return out


def ramp_lane(prefix: str, y: float, deg: float, colour, mu) -> str:
    """Flat approach 0.5 m, ramp 1.0 m (along the slope) up, 0.6 m top, ramp 1.0 m down.
    Boxes 30 mm thick; each ramp's top face meets the floor / top at its edges."""
    a = math.radians(deg)
    T, L, top = 0.03, 1.0, 0.6
    rise = L * math.sin(a)
    run = L * math.cos(a)
    x_up = START_X + 0.5
    out = ""

    def plank(name, x_low, up: bool):
        # top surface from (x_low, 0) rising (or falling) over 'run'
        cx = x_low + run / 2
        cz = rise / 2
        n = (-math.sin(a), math.cos(a)) if up else (math.sin(a), math.cos(a))
        return box(name, (L, LANE_WIDTH, T), (cx - n[0] * T / 2, y, cz - n[1] * T / 2, 0, -a if up else a, 0),
                   colour, mu)

    out += plank(f"{prefix}_up", x_up, True)
    out += box(f"{prefix}_top", (top, LANE_WIDTH, rise), (x_up + run + top / 2, y, rise / 2, 0, 0, 0), colour, mu)
    out += plank(f"{prefix}_down", x_up + run + top, False)
    return out


def obstacle_lane(y: float) -> str:
    out = ""
    for i, h in enumerate((0.010, 0.020, 0.030, 0.040)):
        x = START_X + 0.5 + i * 0.75
        out += box(f"step_{int(h * 1000)}mm", (0.20, LANE_WIDTH, h), (x + 0.10, y, h / 2, 0, 0, 0),
                   COLOUR["obstacle"], MU["concrete"])
    return out


def transition_strip(y: float) -> str:
    """H3b surface changes at the far end of the concrete lane: tile then mat."""
    x0 = START_X + LANE_LENGTH + 0.3
    return (slab("trans_tile", x0, 0.8, y, 0.005, COLOUR["tile"], MU["tile"])
            + slab("trans_mat", x0 + 0.8, 0.8, y, 0.006, COLOUR["mat"], MU["mat"]))


def world(ramp_deg: float, seed: int) -> str:
    ys = {name: lane_y(i) for i, name in enumerate(LANES)}
    x_min, x_max = START_X - 1.5, START_X + LANE_LENGTH + 2.5
    y_min, y_max = lane_y(0) - 1.2, lane_y(len(LANES) - 1) + 1.2
    W, D = x_max - x_min, y_max - y_min
    cx, cy = (x_min + x_max) / 2, (y_min + y_max) / 2
    models = []
    floor = box("floor", (W + 2, D + 2, 0.1), (cx, cy, -0.05, 0, 0, 0), COLOUR["concrete"], MU["concrete"])
    models.append(model("lab_floor", floor))
    wall_h = 0.5
    walls = (box("wall_n", (W, 0.1, wall_h), (cx, y_max + 0.05, wall_h / 2, 0, 0, 0), COLOUR["wall"])
             + box("wall_s", (W, 0.1, wall_h), (cx, y_min - 0.05, wall_h / 2, 0, 0, 0), COLOUR["wall"])
             + box("wall_e", (0.1, D, wall_h), (x_max + 0.05, cy, wall_h / 2, 0, 0, 0), COLOUR["wall"])
             + box("wall_w", (0.1, D, wall_h), (x_min - 0.05, cy, wall_h / 2, 0, 0, 0), COLOUR["wall"]))
    models.append(model("lab_walls", walls))
    surface_z = {"tile": 0.005, "mat": 0.012, "sand": 0.010}
    lane_marks = "".join(marks(y, surface_z.get(name, 0.0),
                               LANE_LENGTH if "ramp" not in name else 0.5)
                         for name, y in ys.items())
    models.append(model("lane_marks", lane_marks))
    models.append(model("lane_tile", tile_lane(ys["tile"])))
    models.append(model("lane_mat", mat_lane(ys["mat"])))
    models.append(model("lane_sand", sand_lane(ys["sand"], seed)))
    models.append(model("lane_plywood_ramp", ramp_lane("ply", ys["plywood_ramp"], ramp_deg, COLOUR["plywood"], MU["plywood"])))
    models.append(model("lane_mat_ramp", ramp_lane("matramp", ys["mat_ramp"], ramp_deg, COLOUR["mat"], MU["mat"])))
    models.append(model("lane_obstacles", obstacle_lane(ys["obstacles"])))
    models.append(model("lane_transition", transition_strip(ys["concrete"])))
    lane_table = "\n".join(f"       lane {i + 1} {name:13s} spawn_x:={START_X - 0.25:.2f} spawn_y:={y:+.2f}"
                           for i, (name, y) in enumerate(ys.items()))
    return f"""<?xml version="1.0"?>
<!-- GENERATED by hexapod_simulation/scripts/make_lab_world.py (ramp {ramp_deg:g} deg, seed {seed}).
     Do not edit by hand: change the script and re-run it. Lanes (start line x = {START_X}):
{lane_table}
     mu: concrete {MU['concrete']}, tile {MU['tile']}, mat {MU['mat']}, sand {MU['sand']}, plywood {MU['plywood']}
     (estimates, not measured). Foot mu stays 1.0, so the surface is the limiting friction. -->
<sdf version="1.10">
  <world name="lab_arena">
    <physics name="physics" type="gz">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1</real_time_factor>
    </physics>
    <gravity>0 0 -9.80665</gravity>
    <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
    <plugin filename="gz-sim-user-commands-system" name="gz::sim::systems::UserCommands"/>
    <plugin filename="gz-sim-scene-broadcaster-system" name="gz::sim::systems::SceneBroadcaster"/>
    <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
      <render_engine>ogre2</render_engine>
    </plugin>
    <plugin filename="gz-sim-imu-system" name="gz::sim::systems::Imu"/>
    <plugin filename="gz-sim-contact-system" name="gz::sim::systems::Contact"/>
    <plugin filename="gz-sim-forcetorque-system" name="gz::sim::systems::ForceTorque"/>
    <scene>
      <ambient>0.50 0.50 0.52 1</ambient>
      <background>0.86 0.89 0.93 1</background>
      <shadows>true</shadows>
      <grid>false</grid>
    </scene>
    <light name="sun" type="directional">
      <pose>0 0 6 0 0 0</pose>
      <cast_shadows>true</cast_shadows>
      <direction>-0.35 0.25 -0.9</direction>
      <diffuse>0.85 0.85 0.82 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
    </light>
    <light name="fill" type="directional">
      <pose>0 0 6 0 0 0</pose>
      <cast_shadows>false</cast_shadows>
      <direction>0.4 -0.3 -0.8</direction>
      <diffuse>0.30 0.30 0.32 1</diffuse>
      <specular>0 0 0 1</specular>
    </light>
{''.join('    ' + m for m in models)}  </world>
</sdf>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ramp-deg", type=float, default=15.0, help="ramp angle of lanes 5 and 6 (deg)")
    parser.add_argument("--seed", type=int, default=7, help="sand ripple layout")
    here = os.path.dirname(os.path.abspath(__file__))
    parser.add_argument("--out", default=os.path.join(os.path.dirname(here), "worlds", "lab_arena.sdf"))
    args = parser.parse_args()
    text = world(args.ramp_deg, args.seed)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {args.out}")
    for i, name in enumerate(LANES):
        print(f"  lane {i + 1} {name:13s} spawn_x:={START_X - 0.25:.2f} spawn_y:={lane_y(i):+.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
