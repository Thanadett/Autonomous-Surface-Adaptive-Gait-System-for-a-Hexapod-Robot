"""Shortest cycle of the candidate in-between gaits with the real planner (offline, 24 Dec 2026).

Same rule as gait_fast90.yaml: peak commanded joint speed <= 3.0 rad/s at the full 90 mm stride, body 100 /
step 20 mm; forward and sideways (the direction that sets it). Checks the method on the three existing gaits first (1.25 / 1.68 / 3.15 s).
"""
import sys, numpy as np, yaml
from hexapod_kinematics import CadRobotKinematics, WholeBodyModel
from hexapod_locomotion import gait_transition as gt
from hexapod_locomotion.gait_base import GaitBase
from hexapod_locomotion.planner import CadWalkingPlanner, WalkingSettings
xml = open("results/p4b_course_check/shard_0/e2_robot.urdf", encoding="utf-8").read()
robot, mass = CadRobotKinematics.from_urdf(xml), WholeBodyModel.from_urdf(xml)
L = ("front_left", "middle_left", "rear_left", "front_right", "middle_right", "rear_right")
def gait(name, duty, twelfths): return type(name, (GaitBase,), dict(duty_factor=duty, offsets={l: k / 12 for l, k in zip(L, twelfths)}))
gt.GAITS["mida"] = gait("MidaGait", 7 / 12, (0, 5, 10, 6, 11, 4)); gt.GAITS["midb"] = gait("MidbGait", 0.75, (0, 3, 6, 6, 9, 0))
def run(name, cycle, side):
    duty = gt.GAITS[name].duty_factor; v = 0.09 / (duty * cycle) * 0.995
    p = CadWalkingPlanner(robot, WalkingSettings(cycle_time=cycle, stance_height=0.1, step_height=0.02, max_stride=0.09, foot_reach_offset=0.01,
        lateral_stride_ratio=0.6, lift_with_stride=True, swing_profile="matched_flat", stride_hold_max_stretch=3.5, auto_cadence=False, max_linear_x=0.5, max_linear_y=0.3, max_angular_z=1.0), name, mass)
    cmd = (0.0, 0.6 * v, 0.0) if side else (v, 0.0, 0.0); last = None; pk = 0; ssm = 9; dt = 0.02
    for k in range(int((2.5 + cycle) / dt)):
        p.update(np.array(cmd), dt); a = np.concatenate([p.angles[l] for l in L])
        if last is not None and k * dt > 2.5: pk = max(pk, np.abs(a - last).max() / dt); ssm = min(ssm, p.last_stability_margin)
        last = a
    return pk, ssm * 1000, v * 1000
for name, known in (("tripod", 1.25), ("ripple", 1.68), ("wave", 3.15), ("mida", None), ("midb", None)):
    if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
    lo, hi = 0.8, 4.0
    while hi - lo > 0.02:
        m = (lo + hi) / 2; ok = max(run(name, m, False)[0], run(name, m, True)[0]) <= 3.0; lo, hi = (lo, m) if ok else (m, hi)
    c = known or hi; pk, ssm, v = run(name, c, False)
    print(f"{name}: duty {gt.GAITS[name].duty_factor:.3f} shortest cycle {hi:.2f} s (config {known}); at {c:.2f} s: {v:.0f} mm/s, joint peak {pk:.2f} rad/s, planned SSM min {ssm:.0f} mm", flush=True)
