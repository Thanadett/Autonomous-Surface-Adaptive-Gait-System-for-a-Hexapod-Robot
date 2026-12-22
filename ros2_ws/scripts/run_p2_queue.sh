#!/usr/bin/env bash
# P2 and P5 of the simulation plan, one after the other (19-20 Dec 2026). Finished parts are skipped.
# Waits for a run_plan_parallel.sh started by hand (PID as first argument).
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1   # many small nodes: threads only get in each other's way
if [[ -n "${1:-}" ]]; then while kill -0 "$1" 2>/dev/null; do sleep 20; done; fi
step() {   # plan gait tag [--ai]
  [[ -f "results/$1_$3/done" ]] && { echo "$1_$3 already done"; return; }
  echo "$(date +%T) start $1 $3"; bash scripts/run_plan_parallel.sh "$1" "${slots:-4}" "$2" "$3" "${@:4}"
}
step p2b_ramps gait_fast90.yaml fast90          # only if the run started by hand did not finish
step p2e_switch gait_fast90.yaml blend
step p2e_switch gait_fast90_sw.yaml stop
step p5_foothold gait_fast90.yaml blind
step p5_foothold gait_fast90_fh.yaml fh
slots=3   # with the depth camera: 4 at once starve the plane fit (context invalid)
step p2_data gait_fast90.yaml fast90 --ai
# conditions skipped for an invalid context: one more pass
rm -f results/p2_data_fast90/done; step p2_data gait_fast90.yaml fast90 --ai
echo "$(date +%T) queue finished"
