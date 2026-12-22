#!/usr/bin/env python3
"""Stopwatch times of walk_1m runs: walk command at a standstill -> the body has moved D metres."""
import csv
import os
import sys

import numpy as np

D = 1.0
table: dict = {}
for folder in sys.argv[1:]:
    for row in csv.DictReader(open(os.path.join(folder, "e2_trials.csv"), encoding="utf-8")):
        s = np.load(os.path.join(folder, "samples", row["trial"] + ".npz"))
        t, pos, t0 = s["t"], s["pos"][:, :2], float(row["t_command"])
        yaw = np.radians(float(row["start_yaw_deg"]))
        i0 = int(np.searchsorted(t, t0))
        along = (pos - pos[i0]) @ np.array((np.cos(yaw), np.sin(yaw)))
        times = []
        for d in (0.1, D):
            k = np.nonzero(along >= d)[0]
            if k.size:     # between two 50 Hz samples
                k = int(k[0])
                times.append(t[k - 1] + (d - along[k - 1]) / (along[k] - along[k - 1]) * (t[k] - t[k - 1]) - t0)
            else:
                times.append(np.nan)
        key = (row["gait"], float(row["speed_cmd_m_s"]), os.path.basename(folder.rstrip("/")))
        table.setdefault(key, []).append(times + [float(row["slip_mean_m"]) * 1000, float(row["ssm_min_m"]) * 1000,
                                                  float(row["cot"]), row["success"] == "True"])
print("gait    cmd mm/s  run                   n ok  1 m (s) mean +- SD   first 0.1 m  slip mm  SSM min  CoT")
for (gait, speed, name), values in sorted(table.items()):
    a = np.array(values, float)
    print(f"{gait:7} {speed * 1000:6.0f}    {name:20} {len(a)} {int(a[:, 5].sum())}   {a[:, 1].mean():6.2f} +- "
          f"{a[:, 1].std(ddof=1) if len(a) > 1 else float('nan'):.2f}       {a[:, 0].mean():6.2f}      {a[:, 2].mean():5.1f}   {a[:, 3].min():6.1f}  {a[:, 4].mean():.2f}")
