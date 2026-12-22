"""Terrain pieces spawned into the running world for E3-E5 (no world file per condition).

One Gazebo session serves a whole experiment: before each trial the robot is parked
away from the test area, the terrain piece of the condition is created with Gazebo's
UserCommands services (`gz service /world/<w>/create`), the robot is teleported onto
it, and after the trial the robot is parked again and the piece removed. Parking first
matters: creating a box under the robot or deleting the ramp it stands on would throw
it around (or drop it 0.3 m).

Scenario dicts (from the plan yaml, see config/e3.yaml ... e5.yaml):
  {"type": "flat"}
  {"type": "patch", "mu": 0.3, "soft": false}          E3: friction / soft-floor mat
  {"type": "ramp", "angle_deg": 15}                     E4: plane rising along +x
  {"type": "ramp", "angle_deg": 15, "direction": "down"} H2/H3: plane falling along +x (the
                                                        robot starts near the top, walks down)
  {"type": "obstacle", "height_m": 0.03}                E5: box across the path
  {"type": "rough", "amp_m": 0.02, "seed": 3}           AI pipeline: random-height blocks

Geometry is expressed relative to the nominal start point S = (x0, y0) of the plan
(jitter is applied to the robot only, never to the terrain). Pure functions here
(SDF text, start pose, ground plane) are unit-tested; the gz CLI wrappers are thin.
All CLI calls honour GZ_PARTITION from the environment (scripts/sim_guard.sh).
"""
from __future__ import annotations

import math
import re
import subprocess

# Visual colours: the depth camera cannot see friction, the RGB image can - distinct,
# fixed colours per surface are what a proactive (vision-based) selector learns from.
PATCH_COLOURS = {
    1.0: (0.18, 0.18, 0.20),    # rubber mat, dark grey
    0.6: (0.45, 0.30, 0.15),    # wood / dry soil, brown
    0.3: (0.60, 0.66, 0.72),    # wet tiles, blue-grey
    0.15: (0.86, 0.93, 1.00),   # ice, pale blue-white
}
SOFT_COLOUR = (0.30, 0.50, 0.25)   # foam / grass-like, green
RAMP_COLOUR = (0.55, 0.55, 0.50)
OBSTACLE_COLOUR = (0.90, 0.45, 0.10)

PATCH = {"length": 3.0, "width": 1.2, "thickness": 0.02, "back": 0.4}
RAMP = {"length": 4.0, "width": 1.6, "thickness": 0.20, "back": 0.5, "lift": 0.05, "mu": 0.8}
OBSTACLE = {"depth": 0.20, "width": 1.2, "gap": 0.30, "mu": 0.8}
# rough patch: cell x cell blocks of random height U(amp/4, amp), flush with the ground at
# their base, from `gap` ahead of the start; the robot starts on flat ground just before it
ROUGH = {"cell": 0.10, "length": 1.4, "width": 1.0, "gap": 0.15, "mu": 0.8}
ROUGH_COLOUR = (0.40, 0.35, 0.30)
SOFT = {"mu": 0.8, "kp": 2000.0, "kd": 50.0}   # contact stiffness N/m, damping N s/m (if the engine honours it)


def _colour(mu: float) -> tuple:
    return PATCH_COLOURS.get(round(float(mu), 2), (0.4, 0.4, 0.4))


def box_model_sdf(name: str, size, pose, *, mu: float = 0.8, colour=(0.5, 0.5, 0.5),
                  static: bool = True, mass: float = 1.0, kp: float | None = None,
                  kd: float | None = None) -> str:
    """One-line SDF of a box model (single quotes only, so it fits in a gz text request)."""
    sx, sy, sz = (float(v) for v in size)
    px, py, pz, rr, rp, ry = (float(v) for v in pose)
    contact = ""
    if kp is not None:
        contact = (f"<contact><ode><kp>{kp:g}</kp><kd>{kd if kd is not None else 1.0:g}</kd>"
                   f"<max_vel>0.1</max_vel><min_depth>0.001</min_depth></ode></contact>")
    inertial = ""
    if not static:
        ixx = mass * (sy * sy + sz * sz) / 12.0
        iyy = mass * (sx * sx + sz * sz) / 12.0
        izz = mass * (sx * sx + sy * sy) / 12.0
        inertial = (f"<inertial><mass>{mass:g}</mass><inertia><ixx>{ixx:g}</ixx><iyy>{iyy:g}</iyy>"
                    f"<izz>{izz:g}</izz><ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>")
    r, g, b = colour
    geometry = f"<geometry><box><size>{sx:g} {sy:g} {sz:g}</size></box></geometry>"
    return (
        f"<?xml version='1.0'?><sdf version='1.10'><model name='{name}'>"
        f"<static>{'true' if static else 'false'}</static>"
        f"<pose>{px:.6f} {py:.6f} {pz:.6f} {rr:.6f} {rp:.6f} {ry:.6f}</pose>"
        f"<link name='link'>{inertial}"
        f"<collision name='collision'>{geometry}<surface><friction><ode><mu>{mu:g}</mu><mu2>{mu:g}</mu2>"
        f"</ode></friction>{contact}</surface></collision>"
        f"<visual name='visual'>{geometry}<material><ambient>{r} {g} {b} 1</ambient>"
        f"<diffuse>{r} {g} {b} 1</diffuse></material></visual>"
        f"</link></model></sdf>"
    )


def rough_model_sdf(name: str, start_xy, amp_m: float, seed: int, *, mu: float = ROUGH["mu"],
                    min_m: float | None = None, z0: float = 0.0, length: float | None = None,
                    gap: float | None = None) -> str:
    """One static model, one link, a collision + visual per block (single-quoted SDF)."""
    import numpy as np

    rng = np.random.default_rng(int(seed))
    x0, y0 = float(start_xy[0]), float(start_xy[1])
    c, L, W = ROUGH["cell"], ROUGH["length"] if length is None else float(length), ROUGH["width"]
    gap = ROUGH["gap"] if gap is None else float(gap)
    nx, ny = int(round(L / c)), int(round(W / c))
    r, g, b = ROUGH_COLOUR
    parts = []
    for i in range(nx):
        for j in range(ny):
            h = float(rng.uniform(min_m, amp_m)) if min_m is not None else float(rng.uniform(0.25, 1.0) * amp_m)
            px, py = x0 + gap + (i + 0.5) * c, y0 - W / 2 + (j + 0.5) * c
            geometry = f"<geometry><box><size>{c:g} {c:g} {h:.4f}</size></box></geometry>"
            pose = f"<pose>{px:.4f} {py:.4f} {z0 + h / 2:.4f} 0 0 0</pose>"
            shade = 0.85 + 0.3 * h / max(amp_m, 1e-6)
            parts.append(
                f"<collision name='c{i}_{j}'>{pose}{geometry}<surface><friction><ode><mu>{mu:g}</mu>"
                f"<mu2>{mu:g}</mu2></ode></friction></surface></collision>"
                f"<visual name='v{i}_{j}'>{pose}{geometry}<material><ambient>{r * shade:.3f} {g * shade:.3f} "
                f"{b * shade:.3f} 1</ambient><diffuse>{r * shade:.3f} {g * shade:.3f} {b * shade:.3f} 1</diffuse>"
                f"</material></visual>")
    return (f"<?xml version='1.0'?><sdf version='1.10'><model name='{name}'><static>true</static>"
            f"<link name='link'>{''.join(parts)}</link></model></sdf>")


def terrain(scenario: dict | None, start_xy, name: str) -> dict:
    """Terrain piece of a scenario: {"sdf", "ground_point", "slope_deg", "start_pitch",
    "describe"}; ground_point is where the robot's feet stand (the start point on top of
    the piece), slope_deg the plane angle along +x."""
    x0, y0 = float(start_xy[0]), float(start_xy[1])
    kind = (scenario or {}).get("type", "flat")
    if kind == "flat":
        return {"sdf": None, "ground_point": (x0, y0, 0.0), "slope_deg": 0.0, "start_pitch": 0.0,
                "describe": "flat"}
    if kind == "patch":
        mu = float(scenario.get("mu", SOFT["mu"]))
        soft = bool(scenario.get("soft", False))
        L, W, T, back = PATCH["length"], PATCH["width"], PATCH["thickness"], PATCH["back"]
        sdf = box_model_sdf(name, (L, W, T), (x0 - back + L / 2, y0, T / 2, 0, 0, 0), mu=mu,
                            colour=SOFT_COLOUR if soft else _colour(mu),
                            kp=float(scenario.get("kp", SOFT["kp"])) if soft else None,
                            kd=float(scenario.get("kd", SOFT["kd"])) if soft else None)
        return {"sdf": sdf, "ground_point": (x0, y0, T), "slope_deg": 0.0, "start_pitch": 0.0,
                "describe": f"patch mu={mu:g}{' soft' if soft else ''}"}
    if kind == "ramp":
        down = scenario.get("direction", "up") == "down"
        a = math.radians(float(scenario["angle_deg"])) * (-1.0 if down else 1.0)
        L, W, T, back, lift = RAMP["length"], RAMP["width"], RAMP["thickness"], RAMP["back"], RAMP["lift"]
        # start point S on the top surface; the lower end is at z = lift: 'back' m behind S
        # (uphill) or L - back m ahead of it (downhill)
        zs = lift + (back * math.sin(a) if a >= 0 else -(L - back) * math.sin(a))
        t = (math.cos(a), 0.0, math.sin(a))       # up-slope unit vector
        n = (-math.sin(a), 0.0, math.cos(a))      # surface normal
        centre = [s + t[i] * (L / 2 - back) - n[i] * T / 2 for i, s in enumerate((x0, y0, zs))]
        sdf = box_model_sdf(name, (L, W, T), (*centre, 0.0, -a, 0.0), mu=float(scenario.get("mu", RAMP["mu"])),
                            colour=RAMP_COLOUR)
        return {"sdf": sdf, "ground_point": (x0, y0, zs), "slope_deg": math.degrees(a), "start_pitch": -a,
                "describe": f"ramp {'down ' if down else ''}{abs(math.degrees(a)):g} deg"}
    if kind == "obstacle":
        h = float(scenario["height_m"])
        D, W, gap = OBSTACLE["depth"], OBSTACLE["width"], OBSTACLE["gap"]
        sdf = box_model_sdf(name, (D, W, h), (x0 + gap + D / 2, y0, h / 2, 0, 0, 0),
                            mu=OBSTACLE["mu"], colour=OBSTACLE_COLOUR)
        return {"sdf": sdf, "ground_point": (x0, y0, 0.0), "slope_deg": 0.0, "start_pitch": 0.0,
                "describe": f"obstacle {h * 1000:.0f} mm at {gap:g} m",
                "obstacle_x": (x0 + gap, x0 + gap + D)}
    if kind == "rough":
        amp = float(scenario["amp_m"])
        low = scenario.get("min_m")
        sdf = rough_model_sdf(name, (x0, y0), amp, int(scenario.get("seed", 0)),
                              mu=float(scenario.get("mu", ROUGH["mu"])), min_m=None if low is None else float(low))
        span = f"{float(low) * 1000:.0f}-{amp * 1000:.0f}" if low is not None else f"{amp * 1000:.0f}"
        return {"sdf": sdf, "ground_point": (x0, y0, 0.0), "slope_deg": 0.0, "start_pitch": 0.0,
                "describe": f"rough {span} mm (seed {int(scenario.get('seed', 0))})"}
    if kind == "course":
        return course(scenario, (x0, y0), name)
    raise ValueError(f"unknown scenario type {kind!r}")


def course_layout(scenario: dict, start_xy, name: str) -> dict:
    """Course from a list of segments starting on level ground at the start point and going
    along +x: {"flat": length_m} | {"rough": length_m, min_m, amp_m, seed} | {"ramp": run_m,
    "deg": angle} (uphill; deg < 0 = downhill). A course whose first segment is a downhill ramp
    starts on that ramp (19 Dec 2026, ramp -> flat of H3b). Used when the course ends on a ramp (no convex top edge: the
    blind planner loses the front feet over a ramp-top break, check runs 18 Dec 2026).
    Level parts at height 0 use the world ground; raised ones get a support box."""
    x0, y0 = float(start_xy[0]), float(start_xy[1])
    W, T = RAMP["width"], RAMP["thickness"]
    lead = float(scenario.get("lead_m", 0.3))           # level ground behind the start point
    layout, rise, low = [dict(s) for s in scenario["layout"]], 0.0, 0.0
    for s in layout:
        rise += float(s["ramp"]) * math.sin(math.radians(float(s["deg"]))) if "ramp" in s else 0.0
        low = min(low, rise)
    z_start = -low                                      # 0 unless the course goes below its start
    start_deg = float(layout[0]["deg"]) if "ramp" in layout[0] else 0.0
    if start_deg < 0:
        lead = 0.5
        a0 = math.radians(start_deg)
        layout[0]["ramp"] = float(layout[0]["ramp"]) + lead
        x, z = x0 - lead * math.cos(a0), z_start - lead * math.sin(a0)
        lead *= math.cos(a0)
    else:
        layout.insert(0, {"flat": lead})
        start_deg = 0.0
        x, z = x0 - lead, z_start
    mu = float(scenario.get("mu", 0.8))
    links, profile, goal = [], [], -lead

    def link(sdf: str, label: str) -> str:
        head = sdf[:sdf.index("<link")]
        pose = re.search(r"<pose>[^<]*</pose>", head)
        body = sdf[sdf.index("<link"):sdf.rindex("</link>") + len("</link>")]
        return re.sub(r"<link name=['\"][^'\"]*['\"]>", f"<link name='{label}'>{pose.group(0) if pose else ''}",
                      body, count=1)

    for i, seg in enumerate(layout):
        if "ramp" in seg:
            run, a = float(seg["ramp"]), math.radians(float(seg["deg"]))
            t, n = (math.cos(a), 0.0, math.sin(a)), (-math.sin(a), 0.0, math.cos(a))
            centre = [s + t[k] * run / 2 - n[k] * T / 2 for k, s in enumerate((x, y0, z))]
            links.append(link(box_model_sdf("r", (run, W, T), (*centre, 0.0, -a, 0.0),
                                             mu=float(seg.get("mu", mu)), colour=RAMP_COLOUR), f"seg{i}"))
            profile.append((x, x + run * math.cos(a), math.degrees(a), x, z))
            x, z = x + run * math.cos(a), z + run * math.sin(a)
            goal += run * math.cos(a)
            continue
        length = float(seg.get("flat", seg.get("rough", 0.0)))
        if z > 1e-6:
            links.append(link(box_model_sdf("f", (length, W, z), (x + length / 2, y0, z / 2, 0, 0, 0), mu=mu,
                                            colour=_colour(mu)), f"seg{i}"))
        if "rough" in seg:
            links.append(link(rough_model_sdf("b", (x, y0), float(seg.get("amp_m", 0.03)), int(seg.get("seed", 0)),
                                              mu=mu, min_m=seg.get("min_m"), z0=z, length=length, gap=0.0),
                              f"seg{i}b"))
        profile.append((x, x + length, 0.0, x, z))
        x += length
        goal += length
    if z > 1e-6:   # run-out at the end
        links.append(link(box_model_sdf("f", (0.6, W, z), (x + 0.3, y0, z / 2, 0, 0, 0), mu=mu,
                                        colour=_colour(mu)), "end"))
        profile.append((x, x + 0.6, 0.0, x, z))
    profile[0] = (x0 - 10.0,) + tuple(profile[0][1:])
    profile[-1] = profile[-1][:1] + (profile[-1][1] + 10.0,) + profile[-1][2:]
    sdf = (f"<?xml version='1.0'?><sdf version='1.10'><model name='{name}'><static>true</static>"
           f"{''.join(links)}</model></sdf>")
    goal -= float(scenario.get("end_margin_m", 0.1))
    return {"sdf": sdf, "ground_point": (x0, y0, z_start), "slope_deg": start_deg,
            "start_pitch": -math.radians(start_deg),
            "metric_slope_deg": 0.0, "profile": tuple(profile), "course_length_m": goal,
            "describe": "course " + " -> ".join(
                (f"ramp {s['deg']:g} deg {s['ramp']:g} m" if "ramp" in s else
                 f"rough {float(s.get('min_m', 0)) * 1000:.0f}-{float(s.get('amp_m', 0.03)) * 1000:.0f} mm {s['rough']:g} m"
                 if "rough" in s else f"flat {s['flat']:g} m") for s in scenario["layout"])}


def course(scenario: dict, start_xy, name: str) -> dict:
    """Mixed-terrain course (user, 18 Dec 2026): ramp up -> plateau (flat) -> rough blocks on
    the plateau -> plateau (flat), all along +x, one static model.

    The robot starts on the ramp like the ramp trials (a concave flat -> ramp transition is
    not used: the blind swing clips the ramp toe, see the IS-PAIR Fig. 1 notes). Keys:
    ramp_deg, ramp_mu, ramp_run_m (along the slope from the start), plateau_mu, flat1_m,
    rough {min_m, amp_m, seed, length_m}, flat2_m. The piece carries "profile": segments
    (x_from, x_to, slope_deg, z at x_from) for the fall rule, and "metric_slope_deg" 0:
    progress is measured horizontally along +x over the whole course.
    """
    if "layout" in scenario:
        return course_layout(scenario, start_xy, name)
    x0, y0 = float(start_xy[0]), float(start_xy[1])
    a = math.radians(float(scenario["ramp_deg"]))
    run, back, lift, T, W = float(scenario.get("ramp_run_m", 0.6)), RAMP["back"], RAMP["lift"], RAMP["thickness"], RAMP["width"]
    zs = lift + back * math.sin(a)
    L = back + run
    t, n = (math.cos(a), 0.0, math.sin(a)), (-math.sin(a), 0.0, math.cos(a))
    centre = [s + t[i] * (L / 2 - back) - n[i] * T / 2 for i, s in enumerate((x0, y0, zs))]
    ramp_mu = float(scenario.get("ramp_mu", 0.9))
    ramp = box_model_sdf("ramp", (L, W, T), (*centre, 0.0, -a, 0.0), mu=ramp_mu, colour=RAMP_COLOUR)
    x_top, z_top = x0 + run * math.cos(a), zs + run * math.sin(a)
    # optional transition ramp at the top (fillet_deg over fillet_run_m): a 30 deg -> 0 break
    # high-centres the body on the edge (check run 18 Dec: Tripod and AI stalled at the top)
    extra_links, profile_ramps = [], [(x0 - 10.0, x_top, math.degrees(a), x0, zs)]
    f_run = float(scenario.get("fillet_run_m", 0.0))
    if f_run > 0:
        fa = math.radians(float(scenario.get("fillet_deg", 15.0)))
        ft, fn = (math.cos(fa), 0.0, math.sin(fa)), (-math.sin(fa), 0.0, math.cos(fa))
        fcentre = [s + ft[i] * f_run / 2 - fn[i] * T / 2 for i, s in enumerate((x_top, y0, z_top))]
        extra_links.append(box_model_sdf("fillet", (f_run, W, T), (*fcentre, 0.0, -fa, 0.0), mu=ramp_mu,
                                         colour=RAMP_COLOUR))
        x_f, z_f = x_top + f_run * math.cos(fa), z_top + f_run * math.sin(fa)
        profile_ramps.append((x_top, x_f, math.degrees(fa), x_top, z_top))
        x_top, z_top = x_f, z_f
    rough = dict(scenario.get("rough") or {})
    flat1, flat2 = float(scenario.get("flat1_m", 0.5)), float(scenario.get("flat2_m", 0.5))
    rough_len = float(rough.get("length_m", 0.6))
    plateau_len = flat1 + rough_len + flat2 + 0.6
    plateau_mu = float(scenario.get("plateau_mu", 0.8))
    plateau = box_model_sdf("plateau", (plateau_len, W, z_top), (x_top + plateau_len / 2, y0, z_top / 2, 0, 0, 0),
                            mu=plateau_mu, colour=_colour(plateau_mu))
    blocks = rough_model_sdf("rough", (x_top + flat1, y0), float(rough.get("amp_m", 0.03)), int(rough.get("seed", 0)),
                             mu=plateau_mu, min_m=rough.get("min_m"), z0=z_top, length=rough_len, gap=0.0)

    def link(sdf: str, label: str) -> str:
        """The <link> of a single-model SDF, renamed, with the model's <pose> moved onto it
        (box_model_sdf poses the model, not the link)."""
        head = sdf[:sdf.index("<link")]
        pose = re.search(r"<pose>[^<]*</pose>", head)
        body = sdf[sdf.index("<link"):sdf.rindex("</link>") + len("</link>")]
        return re.sub(r"<link name=['\"][^'\"]*['\"]>", f"<link name='{label}'>{pose.group(0) if pose else ''}",
                      body, count=1)

    sdf = (f"<?xml version='1.0'?><sdf version='1.10'><model name='{name}'><static>true</static>"
           f"{link(ramp, 'ramp')}{''.join(link(e, f'fillet{i}') for i, e in enumerate(extra_links))}"
           f"{link(plateau, 'plateau')}{link(blocks, 'rough')}</model></sdf>")
    # fall-rule planes: ramp z(x) = zs + (x - x0) tan a, [fillet], plateau z = z_top
    profile = tuple(profile_ramps) + ((x_top, x_top + plateau_len, 0.0, x_top, z_top),)
    goal = run * math.cos(a) + (f_run * math.cos(fa) if f_run > 0 else 0.0) + flat1 + rough_len + flat2
    return {"sdf": sdf, "ground_point": (x0, y0, zs), "slope_deg": math.degrees(a), "start_pitch": -a,
            "metric_slope_deg": 0.0, "profile": profile, "course_length_m": goal,
            "describe": (f"course ramp {math.degrees(a):g} deg / mu {ramp_mu:g} -> flat {flat1:g} m -> rough "
                         f"{rough.get('min_m', 0) * 1000:.0f}-{float(rough.get('amp_m', 0.03)) * 1000:.0f} mm "
                         f"{rough_len:g} m -> flat {flat2:g} m")}


def start_pose(ground_point, slope_deg: float, base_height: float, x: float, y: float, yaw: float):
    """Robot base pose standing on the plane through ground_point (slope along +x):
    position = point of the plane under (x, y) + normal * base_height, orientation
    R = Rz(yaw) Ry(-slope). Returns (x, y, z, qx, qy, qz, qw)."""
    a = math.radians(slope_deg)
    gx, gy, gz = ground_point
    surface_z = gz + (x - gx) * math.tan(a)
    n = (-math.sin(a), 0.0, math.cos(a))
    px, py, pz = x + n[0] * base_height, y + n[1] * base_height, surface_z + n[2] * base_height
    cz, sz = math.cos(yaw / 2), math.sin(yaw / 2)
    cy, sy = math.cos(-a / 2), math.sin(-a / 2)
    return px, py, pz, -sz * sy, cz * sy, sz * cy, cz * cy


# -- gz CLI -------------------------------------------------------------------

def _gz_service(args: list[str], timeout_s: float = 15.0) -> tuple[bool, str]:
    try:
        result = subprocess.run(["gz", "service"] + args, capture_output=True, text=True, timeout=timeout_s)
    except (OSError, subprocess.TimeoutExpired) as error:
        return False, str(error)
    output = (result.stdout + result.stderr).strip()
    return result.returncode == 0 and "true" in result.stdout, output


def gz_create(world: str, sdf: str) -> tuple[bool, str]:
    request = 'sdf: "' + sdf.replace('"', "'") + '" allow_renaming: false'
    return _gz_service(["-s", f"/world/{world}/create", "--reqtype", "gz.msgs.EntityFactory",
                        "--reptype", "gz.msgs.Boolean", "--timeout", "5000", "--req", request])


def gz_remove(world: str, name: str) -> tuple[bool, str]:
    return _gz_service(["-s", f"/world/{world}/remove", "--reqtype", "gz.msgs.Entity",
                        "--reptype", "gz.msgs.Boolean", "--timeout", "5000",
                        "--req", f'name: "{name}" type: MODEL'])


def gz_set_pose(world: str, model: str, x, y, z, qx=0.0, qy=0.0, qz=0.0, qw=1.0) -> tuple[bool, str]:
    request = (f'name: "{model}" position: {{x: {x:.5f} y: {y:.5f} z: {z:.5f}}} '
               f"orientation: {{x: {qx:.8f} y: {qy:.8f} z: {qz:.8f} w: {qw:.8f}}}")
    return _gz_service(["-s", f"/world/{world}/set_pose", "--reqtype", "gz.msgs.Pose",
                        "--reptype", "gz.msgs.Boolean", "--timeout", "5000", "--req", request])


def parse_model_position(text: str, name: str):
    """Position (x, y, z) of `name` in a printed gz.msgs.Pose_V (zero fields are omitted
    by the protobuf text format and read as 0). None when the model is not in the text."""
    for block in re.finditer(r"pose\s*\{(.*?)\n\}", text, re.S):
        body = block.group(1)
        if not re.search(r'name:\s*"' + re.escape(name) + r'"', body):
            continue
        match = re.search(r"position\s*\{([^}]*)\}", body)
        values = {"x": 0.0, "y": 0.0, "z": 0.0}
        if match:
            for axis, value in re.findall(r"([xyz]):\s*([-+0-9.eE]+)", match.group(1)):
                values[axis] = float(value)
        return values["x"], values["y"], values["z"]
    return None


def parse_model_names(text: str) -> set[str]:
    """Names of every pose entry in a printed gz.msgs.Pose_V (models and links)."""
    names = set()
    for block in re.finditer(r"pose\s*\{(.*?)\n\}", text, re.S):
        match = re.search(r'name:\s*"([^"]*)"', block.group(1))
        if match:
            names.add(match.group(1))
    return names


def gz_pose_info(world: str, timeout_s: float = 10.0) -> str | None:
    """One message of /world/<w>/pose/info (all entities, static ones included) as text."""
    try:
        result = subprocess.run(["gz", "topic", "-e", "-n", "1", "-t", f"/world/{world}/pose/info"],
                                capture_output=True, text=True, timeout=timeout_s)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout if "pose" in result.stdout else None


def gz_model_names(world: str, timeout_s: float = 10.0) -> set[str] | None:
    """Entity names currently in the world; None when the pose topic cannot be read."""
    text = gz_pose_info(world, timeout_s)
    return None if text is None else parse_model_names(text)


def gz_model_position(world: str, name: str, timeout_s: float = 10.0):
    try:
        result = subprocess.run(["gz", "topic", "-e", "-n", "1", "-t", f"/world/{world}/pose/info"],
                                capture_output=True, text=True, timeout=timeout_s)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return parse_model_position(result.stdout, name)
