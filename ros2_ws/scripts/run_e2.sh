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
#   bash scripts/run_e2.sh --real --hw hw_v2_est --plan s1_flat     # hardware set (hexapod_bringup/config/hw_sets.yaml)
#   bash scripts/run_e2.sh --real --hw-override "{servo_tau_s: 0.1}" --tag tau0.1 --plan s1_flat   # one value changed
#   bash scripts/run_e2.sh --real --step 0.0005 --tag step0.5ms --plan s1_flat                     # physics step (s)
#        --tag NAME writes to results/<plan>_NAME; --hw other than hw_v1 does so by itself
#
# Results: ros2_ws/results/<plan>/ (e2_summary.md, e2_trials.csv, e2_meta.json, samples/, run_e2_log.txt);
# full launch output: ros2_ws/log/run_e2_launch.log
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ws="$(dirname -- "$script_dir")"
cd -- "$ws"

build=0; quick=0; real=false; ai=false; plan="e2"; slot=""; headless=false; hw="hw_v1"; hw_over=""; step=""; tag=""; gait_cfg=""; runner_args=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --build) build=1 ;;
    --quick) quick=1 ;;
    --real) real=true ;;
    --ai) ai=true ;;   # also renders the depth camera (slower)
    --plan) plan="$2"; shift ;;
    --slot) slot="$2"; headless=true; shift ;;   # parallel runs have no GUI
    --headless) headless=true ;;
    --hw) hw="$2"; shift ;;
    --hw-override) hw_over="$2"; shift ;;
    --step) step="$2"; shift ;;
    --tag) tag="$2"; shift ;;
    --gait-config) gait_cfg="$2"; shift ;;   # a file of hexapod_locomotion/config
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
export HEXAPOD_GAIT_CONFIG="${gait_cfg:-gait.yaml}"   # action space / reward of the AI pipeline
export COLCON_BUILD_BASE="$build_base" COLCON_INSTALL_BASE="$install_base"

if [[ $real != true && ( "$hw" != hw_v1 || -n "$hw_over" ) ]]; then
  echo "--hw / --hw-override need --real" >&2; exit 2
fi
if [[ -z "$tag" && ( -n "$hw_over" || -n "$step" || -n "$gait_cfg" ) ]]; then
  echo "--hw-override / --step / --gait-config change the simulation: give the results their own --tag" >&2; exit 2
fi
[[ "$hw" != hw_v1 ]] && tag="$hw${tag:+_$tag}"
out_dir="$ws/results/$plan${tag:+_$tag}"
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
log "=== run_e2 $(date -Iseconds)  plan=$plan build=$build_base install=$install_base quick=$quick real=$real ai=$ai hw=$hw override=${hw_over:-none} step=${step:-world} args=${runner_args[*]:-} ==="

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

launch_log="$ws/log/run_e2_launch${tag:+_$tag}${log_suffix}.log"
world="flat_world.sdf"
if [[ -n "$step" ]]; then
  world="$ws/log/flat_world_step_${step}.sdf"   # an absolute path is used as is
  sed "s|<max_step_size>[^<]*<|<max_step_size>${step}<|" src/hexapod_simulation/worlds/flat_world.sdf > "$world"
  grep -q "<max_step_size>${step}<" "$world" || { log "ABORT: could not set the physics step"; exit 1; }
fi
hw_args=()
[[ -n "$hw_over" ]] && hw_args=("hw_overrides:=$hw_over")
setsid ros2 launch hexapod_bringup sim.launch.py world:="$world" use_rviz:=false use_camera:=$ai \
  real_constraints:=$real ai_pipeline:=$ai headless:=$headless hw_set:="$hw" gait_config:="${gait_cfg:-gait.yaml}" "${hw_args[@]}" \
  > "$launch_log" 2>&1 &
launch_pid=$!
cleanup() { sim_guard_stop "$launch_pid" 2>&1 | tee -a "$log_file"; }
trap cleanup EXIT

extra=(--config "$(ros2 pkg prefix --share hexapod_evaluation)/config/$plan.yaml")
[[ $quick -eq 1 ]] && extra+=(--quick)
[[ -n "$gait_cfg" ]] && extra+=(--gait-config "$(ros2 pkg prefix --share hexapod_locomotion)/config/$gait_cfg")
[[ $real == true && -z "$hw_over" ]] && extra+=(--expect-hw "$hw")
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
