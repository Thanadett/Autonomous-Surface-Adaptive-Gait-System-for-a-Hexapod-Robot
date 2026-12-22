#!/usr/bin/env bash
# Follow-up of P1 (19 Dec 2026): is the Tripod's loss of the 35 deg ramp with the CoM 20 mm further
# back a property of gait_fast90 or also of the old 50 mm gait?  Plus fast90 unchanged ("fixcheck"):
# four simulations at once, so it also shows whether the recorder fix removed the false contacts.
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
run() {   # slot tag gait [override]
  local extra=(); [[ -n "${4:-}" ]] && extra=(--hw-override "$4")
  sleep $(($1 * 4))
  SIM_GUARD_PARALLEL=1 ROS_DOMAIN_ID=$((60 + $1)) bash scripts/run_e2.sh --real --headless --gait-config "$3" \
    --tag "$2" --plan p1_sens "${extra[@]}" > /dev/null 2>&1 && touch "results/p1_sens_$2/done"
  echo "$(date +%T) $2: $(grep -cE ': (OK|FAIL)' "results/p1_sens_$2/run_e2_log.txt") trials"
}
run 0 fixcheck gait_fast90.yaml &
run 1 stride50_com-20mm gait.yaml "{com_x_shift_m: -0.02}" &
run 2 stride50_com-40mm gait.yaml "{com_x_shift_m: -0.04}" &
run 3 com-10mm gait_fast90.yaml "{com_x_shift_m: -0.01}" &
wait
