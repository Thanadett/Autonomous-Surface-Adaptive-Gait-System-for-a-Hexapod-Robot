"""What posture did each policy really walk with in P4b? Commanded lift per swing and body height, from the
joint angles in the samples (24 Dec 2026)."""
import glob, re, numpy as np, pandas as pd
from hexapod_kinematics import CadRobotKinematics, LEGS
R = "results/p4b_course_fast90/shard_0/"; robot = CadRobotKinematics.from_urdf(open(R + "e2_robot.urdf", encoding="utf-8").read())
rows = []
for f in sorted(glob.glob(R + "samples/*.npz")):
    c, p = re.search(r"course_([A-Z])_(.+)_\d+\.npz", f).groups(); d = np.load(f); q, sw = d["q"][::2], d["swing_plan"][::2] > 0.5
    z = np.array([[robot.legs[l].forward(a[3 * i:3 * i + 3])[2] for i, l in enumerate(LEGS)] for a in q[::1]])
    lifts = []
    for i in range(6):
        e = np.flatnonzero(np.diff(np.r_[0, sw[:, i].astype(int), 0])); 
        lifts += [z[a:b, i].max() - 0.5 * (z[max(a - 1, 0), i] + z[min(b, len(z) - 1), i]) for a, b in zip(e[::2], e[1::2]) if b - a > 3]
    body = np.where(sw, np.nan, -z); body = np.nanmedian(body, 1)
    rows.append(dict(course=c, pol=p, lift=np.median(lifts) * 1e3, low=np.mean(np.array(lifts) < 0.022), body=np.nanmedian(body) * 1e3, body_sd=np.nanstd(body) * 1e3))
d = pd.DataFrame(rows); print(d.groupby(["course", "pol"]).mean().round(2).to_string())
