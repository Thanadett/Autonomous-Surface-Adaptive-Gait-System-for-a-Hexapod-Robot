#!/usr/bin/env bash
# E2 (basic gaits on flat ground, chapter 4.1.2) in one command:
#   sim.launch.py (flat_world, no RViz, no depth-camera rendering) + e2_runner, which
#   runs every trial in the same simulation (teleport to the start between trials) and
#   writes the tables. Plan: src/hexapod_evaluation/config/e2.yaml.
#
#   bash scripts/run_e2.sh --build               # colcon build first
#   bash scripts/run_e2.sh --quick               # 2 trials x 0.5 m per condition (~5-10 min)
#   bash scripts/run_e2.sh                       # full plan: 5 conditions x 10 trials x 2 m (~1-1.5 h)
#   bash scripts/run_e2.sh --plan e2b            # E2b: body height x step height (config/e2b.yaml, ~2 h)
#   bash scripts/run_e2.sh -- --gaits wave --n 3 --bag   # anything after -- goes to e2_runner
#   bash scripts/run_e2.sh --real --plan s2_ramp_ladder   # real robot's constraints (sim.launch.py real_constraints:=true)
#   bash scripts/run_e2.sh --real --ai --plan ai_collect  # AI pipeline: depth camera + terrain_estimator + gait_selector
#   bash scripts/run_e2.sh --real --ai --plan ai_collect --slot 1/3 -- --resume
#        parallel run 1 of 3 (own ROS_DOMAIN_ID, no sweep of the others, results/<plan>/shard_1,
#        runner --shard 1/3); start all slots at once with scripts/run_ai_parallel.sh
#
# Results: ros2_ws/results/<plan>/ (e2_summary.md, e2_trials.csv, e2_meta.json, samples/, run_e2_log.txt);
# full launch output: ros2_ws/log/run_e2_launch.log
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ws="$(dirname -- "$script_dir")"
cd -- "$ws"

build=0; quick=0; real=false; ai=false; plan="e2"; slot=""; headless=false; runner_args=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --build) build=1 ;;
    --quick) quick=1 ;;
    --real) real=true ;;
    --ai) ai=true ;;   # also renders the depth camera (slower)
    --plan) plan="$2"; shift ;;
    --slot) slot="$2"; headless=true; shift ;;   # parallel runs have no GUI
    --headless) headless=true ;;
    --) shift; runner_args=("$@"); break ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
  shift
done

# Same environment rules as build.sh / run_e1.sh: system Python 3.12 for ROS 2 Jazzy,
# build_final1/install_final1 when build/ is the old non-symlink build.
export PATH="/usr/bin:$PATH"
build_base="build"; install_base="install"
stale="$ws/build/hexapod_interfaces/ament_cmake_python/hexapod_interfaces/hexapod_interfaces"
if [[ -d "$ws/build_final1" || ( -d "$stale" && ! -L "$stale" ) ]]; then
  build_base="build_final1"; install_base="install_final1"
fi
export COLCON_BUILD_BASE="$build_base" COLCON_INSTALL_BASE="$install_base"

out_dir="$ws/results/$plan"
log_suffix=""
if [[ -n "$slot" ]]; then
  k="${slot%/*}"
  out_dir="$out_dir/shard_$k"
  log_suffix="_$k"
  export SIM_GUARD_PARALLEL=1 ROS_DOMAIN_ID=$((40 + k))
  runner_args=(--shard "$slot" "${runner_args[@]}")
fi
mkdir -p "$out_dir" "$ws/log"
log_file="$out_dir/run_e2_log.txt"
: > "$log_file"
log() { echo "$@" | tee -a "$log_file"; }
log "=== run_e2 $(date -Iseconds)  plan=$plan build=$build_base install=$install_base quick=$quick real=$real ai=$ai args=${runner_args[*]:-} ==="

set +u; source /opt/ros/jazzy/setup.bash; set -u
if [[ $build -eq 1 ]]; then
  log "--- build ---"
  bash ./scripts/build.sh > "$ws/log/run_e2_build.log" 2>&1
  status=$?
  tail -n 15 "$ws/log/run_e2_build.log" | tee -a "$log_file"
  if [[ $status -ne 0 ]]; then log "BUILD FAILED (exit $status)"; exit 1; fi
fi
if [[ ! -f "$ws/$install_base/setup.bash" ]]; then log "no $install_base/setup.bash - run with --build"; exit 1; fi
set +u; source "$ws/$install_base/setup.bash"; set -u

# Leftover Gazebo/controller_manager from an earlier run would answer this run (sim_guard.sh)
source "$script_dir/sim_guard.sh"
sim_guard_start "$ws" 2>&1 | tee -a "$log_file"
if [[ ${PIPESTATUS[0]} -ne 0 ]]; then log "ABORT: stale simulation still running"; exit 1; fi
export GZ_PARTITION="hexapod_$$_e2"
log "ROS_DOMAIN_ID=${ROS_DOMAIN_ID:-0} slot=${slot:-none}"   # e2_runner's `gz service` teleport inherits it
_SIM_GUARD_WS="$ws"
log "GZ_PARTITION=$GZ_PARTITION"

launch_log="$ws/log/run_e2_launch${log_suffix}.log"
setsid ros2 launch hexapod_bringup sim.launch.py world:=flat_world.sdf use_rviz:=false use_camera:=$ai \
  real_constraints:=$real ai_pipeline:=$ai headless:=$headless \
  > "$launch_log" 2>&1 &
launch_pid=$!
cleanup() { sim_guard_stop "$launch_pid" 2>&1 | tee -a "$log_file"; }
trap cleanup EXIT

extra=(--config "$(ros2 pkg prefix --share hexapod_evaluation)/config/$plan.yaml")
[[ $quick -eq 1 ]] && extra+=(--quick)
log "--- e2_runner ${extra[*]:-} ${runner_args[*]:-} ---"
PYTHONUNBUFFERED=1 ros2 run hexapod_evaluation e2_runner \
  --out "$out_dir" "${extra[@]}" "${runner_args[@]}" 2>&1 | tee -a "$log_file"
status=${PIPESTATUS[0]}

log ""
log "--- launch log: errors / warnings (last 40 lines) ---"
grep -aiE "error|exception|traceback|fail|unable|could not" "$launch_log" | grep -v "gz_frame_id" | tail -n 40 | tee -a "$log_file"
log ""
log "results: $out_dir (exit $status)"
exit "$status"
