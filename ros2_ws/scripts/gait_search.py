"""Is a fourth gait worth adding? Offline search over leg phase offsets (24 Dec 2026; geometry only, no dynamics).

Every sequence on a 1/12-cycle grid (front_left = 0; 12^5) at each duty factor: worst static margin over
the cycle with gait_fast90's 90 mm stride, body parallel to the ground, rigid flat ground, feet at their
nominal reach, CoM fixed in the body. Slope: the CoM projection moves by h tan(slope) downhill.
Top speed: stride / stance time with the swing time interpolated from the three existing gaits.
"""
import itertools, sys, numpy as np
from hexapod_locomotion.planner import CadWalkingPlanner, WalkingSettings
from hexapod_locomotion.tripod_gait import TripodGait
from hexapod_locomotion.ripple_gait import RippleGait
from hexapod_locomotion.wave_gait import WaveGait
from hexapod_kinematics import CadRobotKinematics, WholeBodyModel, SEGMENTS
LEGS = ("front_left", "middle_left", "rear_left", "front_right", "middle_right", "rear_right")
xml = open(sys.argv[1] if len(sys.argv) > 1 else "results/p4b_course_check/shard_0/e2_robot.urdf", encoding="utf-8").read()
robot = CadRobotKinematics.from_urdf(xml)
pl = CadWalkingPlanner(robot, WalkingSettings(stance_height=0.100, foot_reach_offset=0.010))
com = np.asarray(WholeBodyModel.from_urdf(xml).com({f"{l}_{s}_joint": float(a) for l in LEGS for s, a in zip(SEGMENTS, pl.neutral_angles[l])}), float); H = com[2] + 0.100
P = np.array([pl.nominal_feet[l][:2] for l in LEGS]); STRIDE = 0.090
print("CoM (body frame) mm", np.round(com * 1000, 1), " height above ground", round(H * 1000, 1)); print("feet mm\n", np.round(P * 1000))
TH = np.linspace(0, 2 * np.pi, 48, endpoint=False); U = np.array([np.cos(TH), np.sin(TH)])   # (2, 48)
PH = np.arange(24) / 24 + 1e-6
def margins(off, duty, slope_deg):
    """off (n, 6) -> worst margin over the cycle, mm (support function over 48 directions)"""
    c = np.array([com[0] - H * np.tan(np.radians(slope_deg)), com[1]]); best = np.full(len(off), 9.0)
    for ph in PH:
        q = (ph + off) % 1.0; st = q < duty
        x = P[None, :, 0] + STRIDE * (0.5 - q / duty) - c[0]; y = np.broadcast_to(P[None, :, 1] - c[1], x.shape)
        d = x[..., None] * U[0] + y[..., None] * U[1]; d = np.where(st[..., None], d, -9.0)
        best = np.minimum(best, d.max(1).min(1))
    return best * 1000
def speed(duty): return STRIDE / np.interp(duty, [.5, 2 / 3, 5 / 6], [.5 * 1.25, 2 / 3 * 1.68, 5 / 6 * 3.15]) * 1000
SL = (0, 20, 30, -20, -30)
print("\n| gait | duty | speed mm/s | " + " | ".join(f"SSM {s} deg" for s in SL) + " |")
for name, g in (("tripod", TripodGait), ("ripple", RippleGait), ("wave", WaveGait)):
    o = np.array([[g.offsets[l] for l in LEGS]])
    print(f"| {name} | {g.duty_factor:.3f} | {speed(g.duty_factor):.0f} | " + " | ".join(f"{margins(o, g.duty_factor, s)[0]:.0f}" for s in SL) + " |", flush=True)
allo = np.array(list(itertools.product(range(12), repeat=5)), dtype=np.float32) / 12
allo = np.hstack((np.zeros((len(allo), 1), np.float32), allo))
for duty in (0.5, 7 / 12, 2 / 3, 0.75, 5 / 6):
    # rows the support polygon cannot lose: at least 3 feet down at every phase
    cnt = np.min([(((ph + allo) % 1.0) < duty).sum(1) for ph in PH], axis=0); cand = allo[cnt >= 3]
    if not len(cand): print(duty, "no sequence keeps 3 feet down"); continue
    m = {s: np.concatenate([margins(c, duty, s) for c in np.array_split(cand, max(1, len(cand) // 4000))]) for s in (0, 20)}
    for label, sc in (("flat", m[0]), ("20 deg up", m[20]), ("both", np.minimum(m[0], m[20] + 30))):
        i = int(sc.argmax()); print(f"| best {label} | {duty:.3f} | {speed(duty):.0f} | " + " | ".join(f"{margins(cand[i:i + 1], duty, s)[0]:.0f}" for s in SL) + f" | {dict(zip(('LF','LM','LR','RF','RM','RR'), np.round(cand[i] * 12).astype(int)))} /12", flush=True)
