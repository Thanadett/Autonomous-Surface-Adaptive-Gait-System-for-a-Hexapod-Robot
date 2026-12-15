#!/usr/bin/env bash
# Gazebo demo of the swing profiles (trajectory.SWING_PROFILES), 15 Dec 2026.
#   scripts/swing_profile_demo.sh [--gait tripod|ripple|wave] [--world flat_world.sdf] [--keep]
#                                 [-- extra swing_profile_demo.py args, e.g. --speed 0.04]
# Starts the simulation (Gazebo window, no camera / RViz), walks forward with each
# profile in turn (swing_profile_demo.py), prints the table, then stops the simulation
# (--keep leaves it running for manual driving: teleop_keyboard, key p).
set -uo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ws="$(dirname -- "$script_dir")"
cd -- "$ws"
gait="tripod"; world="flat_world.sdf"; keep=0; extra=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --gait) gait="$2"; shift ;;
    --world) world="$2"; shift ;;
    --keep) keep=1 ;;
    --) shift; extra=("$@"); break ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
  shift
done
install_base="install"; [[ -d "$ws/install_final1" ]] && install_base="install_final1"
export PATH="/usr/bin:$PATH"
set +u; source /opt/ros/jazzy/setup.bash; source "$ws/$install_base/setup.bash"; set -u
mkdir -p "$ws/log"
launch_log="$ws/log/swing_profile_demo_launch.log"
source "$script_dir/sim_guard.sh"
sim_guard_start "$ws" || { echo "ABORT: stale simulation still running"; exit 1; }
export GZ_PARTITION="hexapod_$$_swing"
setsid ros2 launch hexapod_bringup sim.launch.py world:="$world" initial_gait:="$gait" \
  use_rviz:=false use_camera:=false > "$launch_log" 2>&1 &
launch_pid=$!
_SIM_GUARD_WS="$ws"
if [[ $keep -eq 0 ]]; then trap 'sim_guard_stop "$launch_pid"' EXIT; fi
/usr/bin/python3 "$script_dir/swing_profile_demo.py" "${extra[@]}"
status=$?
if [[ $keep -eq 1 ]]; then
  echo "simulation left running (GZ_PARTITION=$GZ_PARTITION); drive it with:"
  echo "  ros2 run hexapod_locomotion teleop_keyboard   # p = next swing profile"
fi
exit "$status"
