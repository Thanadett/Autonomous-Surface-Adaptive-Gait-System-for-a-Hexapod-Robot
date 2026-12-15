"""Export one gait cycle per swing profile x gait x step height (planner + IK + FK of the real
URDF, x-z of every leg joint) for the side-by-side animation page (15 Dec 2026).
Run from ros2_ws: python3 scripts/export_swing_animation.py out/gait_frames.json"""
import sys, json, numpy as np
sys.path[:0] = ['src/hexapod_kinematics', 'src/hexapod_locomotion']
from hexapod_kinematics import CadRobotKinematics, LEGS
from hexapod_kinematics.cad_kinematics import _axis_rotation
from hexapod_locomotion import planner as P
from hexapod_locomotion.trajectory import SWING_PROFILES
r = CadRobotKinematics.from_urdf(open('src/hexapod_description/urdf/hexapod.urdf').read())
CT = {'tripod': 0.95, 'ripple': 1.3, 'wave': 2.4}
SPEED = {'tripod': 0.05, 'ripple': 0.05, 'wave': 0.025}
DT = 0.02

def chain(leg, q):
    lk = r.legs[leg]; T = np.eye(4); pts = []
    for j, a in zip(lk.joints, q):
        T = T @ j.origin; pts.append(T[:3, 3].copy())
        R = np.eye(4); R[:3, :3] = _axis_rotation(j.axis, float(a)); T = T @ R
    pts.append((T @ lk.foot_origin)[:3, 3])
    return pts  # coxa, femur, tibia joints, foot (body frame)

out = {"legs": list(LEGS), "dt": DT, "sets": {}}
for step in (0.02, 0.035):
    for gait in CT:
        for prof in SWING_PROFILES:
            p = P.CadWalkingPlanner(r, P.WalkingSettings(step_height=step, max_linear_x=0.1, max_linear_y=0.1,
                                    cycle_time_by_gait=CT, swing_profile=prof), gait)
            cmd = (SPEED[gait], 0, 0)
            for _ in range(int(4 * p.cycle_time_of(gait) / DT) + 100): p.update(cmd, DT)
            # record exactly one cycle from a phase wrap
            last = p.transition.phase % 1.0
            while True:
                p.update(cmd, DT); ph = p.transition.phase % 1.0
                if ph < last: break
                last = ph
            last = p.transition.phase % 1.0
            frames, swing, feet_x, raw = [], [], [], []
            while True:
                q = p.angles
                f = []
                for leg in LEGS:
                    for pt in chain(leg, q[leg]):
                        f += [round(pt[0] * 1e4), round(pt[2] * 1e4)]
                raw.append([[chain(leg, q[leg])[3][0] for leg in LEGS]])
                frames.append(f)
                swing.append(sum(1 << i for i, l in enumerate(LEGS) if p.leg_in_swing[l]))
                p.update(cmd, DT); ph = p.transition.phase % 1.0
                if ph < last: break
                last = ph
            T = len(frames) * DT
            # body speed = stance stroke / stance time (front_left foot, unrounded)
            fx = np.array([r_[0][0] for r_ in raw]); sw0 = np.array([b & 1 for b in swing])
            st = np.where(sw0 == 0)[0]
            v = float((fx[st].max() - fx[st].min()) / ((len(st) - 1) * DT)) if len(st) > 2 else 0.0
            key = f"{gait}|{prof}|{int(step*1000)}"
            out["sets"][key] = {"T": round(T, 3), "v": round(v, 5), "frames": frames, "swing": swing,
                                "scale": round(p.cycle_time_of(gait) / CT[gait], 3)}
            print(key, f"T={T:.2f}s v={v*1000:.1f}mm/s frames={len(frames)}")
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'gait_frames.json', 'w'), separators=(',', ':'))
