#!/usr/bin/env bash
# Run one AI plan as N parallel headless simulations (18 Dec 2026):
#   bash scripts/run_ai_parallel.sh ai_collect 3              # plan, number of slots
#   bash scripts/run_ai_parallel.sh ai_eval 3 --model /abs/path/bandit.npz
# Slot k runs conditions i % N == k into results/<plan>/shard_k (ROS_DOMAIN_ID 40+k, own
# GZ_PARTITION, no sweep of the other runs: scripts/sim_guard.sh SIM_GUARD_PARALLEL). Every slot
# resumes where it stopped. Logs: results/<plan>/shard_k/run_e2_log.txt.
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
plan="${1:?plan}"; n="${2:-3}"; shift 2 || true
pids=()
for ((k = 0; k < n; k++)); do
  bash "$script_dir/run_e2.sh" --real --ai --plan "$plan" --slot "$k/$n" -- --resume "$@" > /dev/null 2>&1 &
  pids+=($!)
  sleep 20   # stagger the starts (Gazebo start-up and controller spawning are the heavy part)
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=$?; done
echo "all $n slots done (last non-zero exit: $status)"
exit "$status"
