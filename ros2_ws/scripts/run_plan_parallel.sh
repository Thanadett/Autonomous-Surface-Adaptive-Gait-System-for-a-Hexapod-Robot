#!/usr/bin/env bash
# One plan as N parallel headless simulations with a chosen gait (19 Dec 2026); resumes.
#   bash scripts/run_plan_parallel.sh PLAN N GAIT_CONFIG TAG [--ai] [-- runner args]
# -> results/PLAN_TAG/shard_k; writes results/PLAN_TAG/done when every slot exits 0.
# A slot that aborts is restarted (resume) up to 5 times.
set -uo pipefail
dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"; cd -- "$dir/.."
plan="${1:?plan}"; n="${2:?slots}"; gait="${3:?gait config}"; tag="${4:?tag}"; shift 4
ai=(); [[ "${1:-}" == --ai ]] && { ai=(--ai); shift; }
[[ "${1:-}" == -- ]] && shift
out="results/${plan}_${tag}"; mkdir -p "$out"
slot() {
  local k="$1"; shift
  sleep $((k * 15))
  for try in 1 2 3 4 5; do
    [[ -f "$out/shard_$k/run_e2_log.txt" ]] && cat "$out/shard_$k/run_e2_log.txt" >> "$out/shard_$k/run_e2_log_all.txt"
    if bash "$dir/run_e2.sh" --real "${ai[@]}" --plan "$plan" --slot "$k/$n" --gait-config "$gait" --tag "$tag" \
        -- --resume "$@" > /dev/null 2>&1; then echo "$(date +%T) $plan slot $k done (try $try)"; return 0; fi
    echo "$(date +%T) $plan slot $k stopped (try $try): $(grep -E 'ABORT|Traceback|Error' "$out/shard_$k/run_e2_log.txt" | tail -1 | cut -c1-200)"
    sleep 20
  done
  return 1
}
pids=(); for ((k = 0; k < n; k++)); do slot "$k" "$@" & pids+=($!); done
bad=0; for p in "${pids[@]}"; do wait "$p" || bad=1; done
[[ $bad == 0 ]] && touch "$out/done"
echo "$(date +%T) $plan $([[ $bad == 0 ]] && echo complete || echo INCOMPLETE): $(cat "$out"/shard_*/e2_trials.csv | grep -vc '^trial,') trials"
exit $bad
