#!/usr/bin/env bash
# Finish P4c (24 Dec 2026): main course, free-posture AI, then redo skipped / camera-starved trials.
#   cd ros2_ws && bash scripts/p4c_resume.sh      safe to stop and start again; one simulation at a time
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
W=$PWD/src/hexapod_evaluation/config
[[ "$(cat /sys/class/power_supply/AC/online 2>/dev/null)" == 0 ]] && { echo "on battery: plug in the charger first"; exit 1; }
for round in 1 2 3; do
  for p in p4c_course p4c_free; do
    [[ -d results/${p}_fast90 ]] && python3 scripts/drop_starved_trials.py "results/${p}_fast90"
    bash scripts/run_plan_parallel.sh $p 1 gait_fast90.yaml fast90 --ai -- --config "$W/$p.yaml" --model "$PWD/results/ai_model_fast90/bandit.npz"
  done
  n=$(cat results/p4c_{course,free}_fast90/shard_0/e2_trials.csv | grep -vc '^trial,')
  b=$(for p in p4c_course p4c_free; do python3 scripts/drop_starved_trials.py "results/${p}_fast90" --dry-run; done | grep -c 'clouds/10 s <')
  echo "ROUND $round $(date +%T): $n/75 trials, $b starved"
  [[ $n -ge 75 && $b == 0 ]] && break
done
echo "P4C FINISHED"
