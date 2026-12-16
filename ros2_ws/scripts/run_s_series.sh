#!/usr/bin/env bash
# IS-PAIR 2027 simulation batch (15 Dec 2026): S-series under the real robot's constraints
# (run_e2.sh --real). Order = priority: S2 ramp ladder (steepest climbable slope per gait x
# friction), S1 flat speed, S6 obstacles. Each plan resumes where it stopped (--resume).
#   bash scripts/run_s_series.sh            # all three
#   bash scripts/run_s_series.sh s1_flat    # one plan
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
plans=("$@"); [[ ${#plans[@]} -eq 0 ]] && plans=(s2_ramp_ladder s1_flat s6_obstacle)
for plan in "${plans[@]}"; do
  echo "=== $(date -Iseconds) $plan ==="
  bash "$script_dir/run_e2.sh" --real --plan "$plan" -- --resume
  echo "=== $(date -Iseconds) $plan exit $? ==="
done
