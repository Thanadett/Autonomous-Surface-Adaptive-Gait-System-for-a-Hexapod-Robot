#!/usr/bin/env bash
# Checks the RPi 5 is ready for the robot. Moves nothing unless --wiggle is given.
#
#   ./rpi5_setup/check_rpi5.sh            # ports, pin mux, Pico answers, ROS build
#   ./rpi5_setup/check_rpi5.sh --wiggle   # also wiggles ch3 (front_left_coxa) once: robot on a stand
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FAIL=0
ok()  { echo "  OK   $*"; }
bad() { echo "  FAIL $*"; FAIL=1; }

echo "== servo board UART"
# pinctrl is not packaged for Ubuntu: fall back to debugfs (needs sudo).
if command -v pinctrl >/dev/null; then mux=$(pinctrl get 14 2>&1)
else mux=$(sudo sh -c "grep -h '^pin 14 ' /sys/kernel/debug/pinctrl/*rp1*/pinmux-pins" 2>&1); fi  # glob as root
if grep -qi 'txd0\|uart0' <<<"$mux"; then ok "GPIO14 = UART0"; else bad "GPIO14 is not UART0: $mux"; fi
[[ -e /dev/hexapod_servo ]] && ok "/dev/hexapod_servo -> $(readlink -f /dev/hexapod_servo)" || bad "/dev/hexapod_servo missing (setup_rpi5.sh, reboot)"
[[ -w /dev/ttyAMA0 ]] && ok "/dev/ttyAMA0 writable" || bad "/dev/ttyAMA0 not writable (group dialout, log in again)"
if grep -q 'ttyAMA0' /proc/consoles; then bad "kernel console on ttyAMA0 (cmdline.txt, reboot)"; else ok "no kernel console on ttyAMA0"; fi
users=$(sudo fuser /dev/ttyAMA0 2>/dev/null | xargs)
if [[ -n "$users" ]]; then bad "ttyAMA0 held by pid(s) $users: $(ps -o comm= -p "${users// /,}" | xargs)"; else ok "ttyAMA0 free"; fi

echo "== Pico 2W IMU"
if [[ -e /dev/hexapod_imu ]]; then
  ok "/dev/hexapod_imu -> $(readlink -f /dev/hexapod_imu)"
  # Ctrl-C then Ctrl-B: MicroPython stops any script and prints its banner.
  reply=$(python3 - <<'EOF'
import serial, time
s = serial.Serial('/dev/hexapod_imu', 115200, timeout=0.5)
s.write(b'\x03\x03'); time.sleep(0.3); s.read_all()
s.write(b'\x02'); time.sleep(0.5)
print(s.read_all().decode(errors='ignore'))
EOF
  )
  if grep -q MicroPython <<<"$reply"; then ok "Pico answers: $(grep -m1 MicroPython <<<"$reply" | tr -d '\r')"; else bad "Pico did not answer (in use by another program?)"; fi
else
  bad "/dev/hexapod_imu missing (Pico not plugged in, or not running MicroPython)"
fi

echo "== ROS"
if [[ -f "$REPO/ros2_ws/install/setup.bash" ]]; then
  set +u  # ROS's setup.bash reads unset variables
  # shellcheck disable=SC1091
  source /opt/ros/jazzy/setup.bash && source "$REPO/ros2_ws/install/setup.bash"
  set -u
  ros2 pkg prefix hexapod_hardware >/dev/null 2>&1 && ok "hexapod_hardware built" || bad "hexapod_hardware not found"
  ros2 pkg prefix imu_filter_madgwick >/dev/null 2>&1 && ok "imu_filter_madgwick installed" || bad "imu_filter_madgwick missing (rosdep)"
else
  bad "ros2_ws not built (setup_rpi5.sh)"
fi

echo "== power"
thr=$(vcgencmd get_throttled 2>/dev/null | cut -d= -f2)
if [[ -z "$thr" ]]; then echo "  ?    vcgencmd not available"
elif [[ "$thr" == "0x0" ]]; then ok "no under-voltage / throttling since boot"
else bad "get_throttled=$thr (0x50000/0x50005 = under-voltage: RPi 5 supply too weak)"; fi

if [[ "${1:-}" == "--wiggle" ]]; then
  echo "== wiggle ch3 (front_left_coxa)"
  python3 "$REPO/esp32_servo_bridge/joint_sweep.py" --port /dev/hexapod_servo --only 3
fi

echo
[[ $FAIL -eq 0 ]] && echo "All checks passed." || echo "Some checks failed (see above)."
exit $FAIL
