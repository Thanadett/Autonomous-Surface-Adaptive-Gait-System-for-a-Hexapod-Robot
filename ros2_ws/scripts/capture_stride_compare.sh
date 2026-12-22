#!/usr/bin/env bash
# Tripod step photos in Gazebo, gait.yaml (stride 50 mm) vs gait_stride80 / 100.yaml (see capture_stride_compare.py).
#   bash scripts/capture_stride_compare.sh [stride50 stride80 stride100]    -> results/figures_stride/ (default: all)
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ws="$(dirname -- "$script_dir")"
cd -- "$ws"
export PATH="/usr/bin:$PATH"
install_base="install"; [[ -d "$ws/install_final1" ]] && install_base="install_final1"
set +u; source /opt/ros/jazzy/setup.bash; source "$ws/$install_base/setup.bash"; set -u
source "$script_dir/sim_guard.sh"
_SIM_GUARD_WS="$ws"
mkdir -p "$ws/log"
status=0
for run in "stride50 gait.yaml 0.95 0.95" "stride80 gait_stride80.yaml 1.6 5.4" "stride100 gait_stride100.yaml 2.0 6.8"; do
  read -r tag config full slow <<< "$run"
  [[ $# -gt 0 && " $* " != *" $tag "* ]] && continue
  sim_guard_start "$ws" || exit 1
  export GZ_PARTITION="hexapod_$$_$tag"
  setsid ros2 launch hexapod_bringup sim.launch.py world:=flat_world.sdf use_rviz:=false use_camera:=false \
    camera_visual:=false headless:=true real_constraints:=true gait_config:="$config" > "$ws/log/stride_$tag.log" 2>&1 &
  launch_pid=$!
  trap 'sim_guard_stop "$launch_pid"' EXIT
  PYTHONUNBUFFERED=1 python3 "$script_dir/capture_stride_compare.py" --tag "$tag" --cycles "$full" "$slow" || status=1
  sim_guard_stop "$launch_pid"
  trap - EXIT
done
exit "$status"
