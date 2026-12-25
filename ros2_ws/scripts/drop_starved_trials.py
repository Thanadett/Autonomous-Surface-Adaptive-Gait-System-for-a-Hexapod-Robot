#!/usr/bin/env python3
"""Drop ai / rule trials that ran with a starved camera, so that --resume runs them again (24 Dec 2026).

    python3 scripts/drop_starved_trials.py results/p4c_course_fast90 [--min 40] [--dry-run]
The selector reads /terrain_features; when the computer is too slow for the depth camera the features go stale
and the policy falls back. Rate = mean clouds per 10 s in terrain_estimator_node's own log during the trial.
The rule looks at the camera rate only, never at the result. Fixed gaits do not use the camera and are kept.
Old rows: e2_trials.starved_<time>.csv, their samples: samples_starved_<time>/. One simulation at a time only.
"""
import argparse
import csv
import glob
import os
import re
import shutil
import time

parser = argparse.ArgumentParser()
parser.add_argument("folder")
parser.add_argument("--min", type=float, default=40.0)
parser.add_argument("--dry-run", action="store_true")
args = parser.parse_args()

reports = []
for path in glob.glob(os.path.expanduser("~/.ros/log/python3_*.log")):
    with open(path, errors="ignore") as handle:
        for stamp, clouds in re.findall(r"\[INFO\] \[([\d.]+)\].*?plane fit.*?\((\d+) clouds\)", handle.read()):
            reports.append((float(stamp), int(clouds)))
for table in sorted(glob.glob(f"{args.folder}/shard_*/e2_trials.csv")):
    shard = os.path.dirname(table)
    with open(table, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields, rows = reader.fieldnames, list(reader)
    bad = []
    for row in rows:
        sample = f"{shard}/samples/{row['trial']}.npz"
        if row["policy"] not in ("ai", "rule") or not os.path.exists(sample):
            continue
        end = os.path.getmtime(sample)
        begin = end - float(row["window_s"]) / max(float(row["rtf"]), 0.1)
        rates = [n for t, n in reports if begin <= t <= end + 10.0]
        rate = sum(rates) / len(rates) if rates else 0.0
        if rate < args.min:
            bad.append(row["trial"])
            print(f"{row['trial']}: {rate:.1f} clouds/10 s < {args.min:g}")
    print(f"{table}: {len(bad)} of {len(rows)} trials starved")
    if args.dry_run or not bad:
        continue
    tag = time.strftime("%Y%m%d_%H%M%S")
    shutil.copy2(table, table.replace(".csv", f".starved_{tag}.csv"))
    os.makedirs(f"{shard}/samples_starved_{tag}")
    for trial in bad:
        shutil.move(f"{shard}/samples/{trial}.npz", f"{shard}/samples_starved_{tag}/")
    with open(table, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(r for r in rows if r["trial"] not in bad)
