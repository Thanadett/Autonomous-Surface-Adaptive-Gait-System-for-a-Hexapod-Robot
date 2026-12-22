#!/usr/bin/env python3
"""Re-score saved trials without false foot contacts (19 Dec 2026). Results folders are not changed.

e2_runner marked a foot as in contact when `t - last_contact <= 0.025`. If the contact message of a
LATER instant was handled before the pose message of time t (a busy PC), the difference is negative
and the foot counts as standing whatever it does. A foot then stands in mid swing, two stances merge
and the swing is counted as slip (and SSM / NESM get an extra foot).
Repair: on terrain that is one known plane, a foot whose ball is > TOL above it is not in contact.
  python3 scripts/slip_check.py results/p1_sens_* --csv out.csv      (rough / mixed terrain is skipped)
"""
import argparse
import csv
import json
import os
import sys

import numpy as np

sys.path[:0] = ["src/hexapod_evaluation", "src/hexapod_kinematics"]
from hexapod_kinematics import WholeBodyModel  # noqa: E402
from hexapod_evaluation.metrics import (TrialSamples, TrialSpec, body_quantities, evaluate,  # noqa: E402
                                        foot_radius_from_urdf, plane_normal)

TOL = 0.005
METRICS = ("slip_mean_m", "slip_max_m", "slip_per_m", "ssm_min_m", "ssm_mean_m", "nesm_min_m", "nesm_p5_m", "cot", "speed_m_s")


def num(row, key):
    return float(row.get(key) or 0.0)


def planar(row):
    text = (row.get("scenario") or "").lower()
    return not any(k in text for k in ("rough", "obstacle", "course", "profile", "down", "soft")) and num(row, "obstacle_h_m") == 0


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("folders", nargs="+")
    p.add_argument("--csv", default="")
    a = p.parse_args()
    out = []
    for folder in a.folders:
        path = os.path.join(folder, "e2_trials.csv")
        if not os.path.exists(path):
            continue
        xml = open(os.path.join(folder, "e2_robot.urdf"), encoding="utf-8").read()
        meta = json.load(open(os.path.join(folder, "e2_meta.json"), encoding="utf-8"))
        model, radius, plan = WholeBodyModel.from_urdf(xml), foot_radius_from_urdf(xml), meta["plan"]
        for row in csv.DictReader(open(path, encoding="utf-8")):
            npz = os.path.join(folder, "samples", row["trial"] + ".npz")
            if not planar(row) or not os.path.exists(npz) or not row.get("t_command"):
                continue
            s = TrialSamples.load(npz)
            if len(s.t) < 3:
                continue
            point = (num(row, "ground_x"), num(row, "ground_y"), num(row, "ground_z"))
            spec = TrialSpec(row["gait"], float(row["speed_cmd_m_s"]), distance_m=float(row["distance_m"]),
                             time_factor=float(plan["time_factor"]), warmup_s=float(row["warmup_s"]),
                             tilt_deg=float(plan["fall"]["tilt_deg"]), min_z_m=float(plan["fall"]["min_z_m"]),
                             slope_deg=num(row, "slope_deg"), ground_point=point)
            centres = body_quantities(s, model)[0]
            clear = (centres - np.asarray(point)) @ np.asarray(plane_normal(spec.slope_deg, 0.0)) - radius
            false = s.contact & (clear > TOL)
            s.contact = s.contact & ~false
            new = evaluate(s, spec, model, t_command=float(row["t_command"]), foot_radius=radius,
                           effort_limit=float(meta.get("effort_limit_nm", 3.29)),
                           velocity_limit=float(meta.get("velocity_limit_rad_s", 3.65)))
            rec = dict(folder=os.path.basename(folder.rstrip("/")), trial=row["trial"], gait=row["gait"],
                       slope=spec.slope_deg, success=row["success"], false_contact_frac=float(false.mean()))
            for k in METRICS:
                rec[k + "_old"], rec[k] = row.get(k, ""), new.get(k, "")
            out.append(rec)
    if a.csv and out:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, list(out[0]))
            writer.writeheader()
            writer.writerows(out)
    print(len(out), "trials on a single plane")


if __name__ == "__main__":
    main()
