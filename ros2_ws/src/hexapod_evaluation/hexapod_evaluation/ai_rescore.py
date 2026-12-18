"""Add NESM columns to logged trials (AI pipeline, 18 Dec 2026).

The reward was changed (user, 18 Dec 2026) to speed + NESM + slip + CoT. Slip and CoT are
already in e2_trials.csv; NESM is computed here from the saved samples (pose, joint angles,
contacts at 50 Hz) with the robot model the trials ran with (e2_robot.urdf), over the same
measurement window as the other metrics (warm-up end .. + window_s). No new trial is run.

    ros2 run hexapod_evaluation ai_rescore --data results/ai_collect
The original csv is kept as e2_trials_before_rescore.csv (first run only).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import shutil

import numpy as np

from hexapod_kinematics import WholeBodyModel

from .metrics import TrialSamples, foot_radius_from_urdf, stability_window


def _f(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def rescore(folder: str) -> tuple[int, int]:
    csv_path = os.path.join(folder, "e2_trials.csv")
    with open(os.path.join(folder, "e2_robot.urdf"), encoding="utf-8") as handle:
        xml = handle.read()
    model, radius = WholeBodyModel.from_urdf(xml), foot_radius_from_urdf(xml)
    with open(csv_path, encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    backup = os.path.join(folder, "e2_trials_before_rescore.csv")
    if not os.path.exists(backup):
        shutil.copyfile(csv_path, backup)
    done = 0
    for row in rows:
        path = os.path.join(folder, "samples", row["trial"] + ".npz")
        t_start = _f(row.get("t_command")) + _f(row.get("warmup_s"))
        if not os.path.exists(path) or not math.isfinite(t_start):
            continue
        samples = TrialSamples.load(path)
        after = np.nonzero(samples.t >= t_start)[0]
        if after.size == 0:
            continue
        i0 = int(after[0])
        window = _f(row.get("window_s"))
        end = int(np.nonzero(samples.t <= samples.t[i0] + (window if math.isfinite(window) else 0.0) + 1e-6)[0][-1])
        try:
            scenario = json.loads(row.get("scenario") or "{}")
        except ValueError:
            scenario = {}
        ground = (_f(row.get("ground_x")), _f(row.get("ground_y")), _f(row.get("ground_z")))
        slope = _f(row.get("slope_deg"))
        row.update(stability_window(samples, model, i0, max(end, i0 + 1), ground, slope if math.isfinite(slope) else 0.0,
                                    float(scenario.get("yaw_deg", 0.0) or 0.0), radius))
        done += 1
    fields = list(rows[0].keys()) if rows else []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with open(csv_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, restval="")
        writer.writeheader()
        writer.writerows(rows)
    return done, len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", default="results/ai_collect")
    args = parser.parse_args()
    done, total = rescore(args.data)
    print(f"NESM added to {done} / {total} trials in {args.data}")


if __name__ == "__main__":
    main()
