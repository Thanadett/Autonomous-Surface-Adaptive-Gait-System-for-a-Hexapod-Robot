#!/usr/bin/env bash
# P0 (repeatability, physics step, hw_v2_est) + P1 (one-at-a-time sensitivity) with gait_fast90.yaml.
#   bash scripts/run_p0_p1.sh [parallel simulations, default 4]     -> results/p1_sens_<tag>/
# Finished runs are skipped and interrupted ones resumed, so it can be stopped and started again.
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
par="${1:-4}"; gait=gait_fast90.yaml
jobs_list=(
  "base|" "repeat|" "step0.5ms|--step 0.0005" "v2|--hw hw_v2_est"
  "tau20ms|--hw-override {servo_tau_s:0.02}" "tau100ms|--hw-override {servo_tau_s:0.1}"
  "mass4.0|--hw-override {mass_delta_kg:-0.4}" "mass4.8|--hw-override {mass_delta_kg:0.4}"
  "com-20mm|--hw-override {com_x_shift_m:-0.02}" "com-40mm|--hw-override {com_x_shift_m:-0.04}"
  "effort2.7|--hw-override {servo_effort_nm:2.7}" "effort3.37|--hw-override {servo_effort_nm:3.37}"
  "mu|"
)
one() {
  local slot="$1" tag="${2%%|*}" opts="${2#*|}" plan=p1_sens args=() extra=()
  [[ "$tag" == mu ]] && plan=p1_sens_mu
  if [[ -n "$opts" ]]; then args=("${opts%% *}" "${opts#* }"); args[1]="${args[1]/:/: }"; fi
  local out="results/${plan}_$tag"; [[ "$tag" == v2 ]] && out="results/${plan}_hw_v2_est_v2"
  if [[ -f "$out/done" ]]; then return; fi
  [[ -f "$out/e2_trials.csv" ]] && extra=(-- --resume)
  if SIM_GUARD_PARALLEL=1 ROS_DOMAIN_ID=$((50 + slot)) bash scripts/run_e2.sh --real --headless --gait-config $gait \
      --tag "$tag" --plan "$plan" "${args[@]}" "${extra[@]}" > /dev/null 2>&1; then touch "$out/done"; fi
  echo "$(date +%T) $tag: $(grep -cE ': (OK|FAIL)' "$out/run_e2_log.txt") trials $([[ -f $out/done ]] && echo done || echo INCOMPLETE)"
}
for ((k = 0; k < par; k++)); do
  (sleep $((k * 4)); for ((i = k; i < ${#jobs_list[@]}; i += par)); do one "$k" "${jobs_list[$i]}"; done) &
done
wait
