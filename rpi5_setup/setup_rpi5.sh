#!/usr/bin/env bash
# One-time setup of the RPi 5 (Ubuntu 24.04 + ROS 2 Jazzy) as the robot computer:
#   1. UART0 on GPIO14 (pin 8) for the servo board  -> /dev/ttyAMA0 (/dev/hexapod_servo)
#   2. udev names for the servo UART and the Pico 2W IMU (/dev/hexapod_imu)
#   3. user in group dialout
#   4. rosdep + colcon build of ros2_ws
# Safe to run again. Needs sudo. Reboot afterwards if it says so.
#
#   cd ~/49x_Hexapod && ./rpi5_setup/setup_rpi5.sh            # everything
#   ./rpi5_setup/setup_rpi5.sh --no-build                      # system setup only
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG=/boot/firmware/config.txt
CMDLINE=/boot/firmware/cmdline.txt
BUILD=1
[[ "${1:-}" == "--no-build" ]] && BUILD=0
NEED_REBOOT=0

if [[ "$(uname -m)" != "aarch64" ]] || ! grep -q "Raspberry Pi 5" /proc/device-tree/model 2>/dev/null; then
  echo "This is not an RPi 5; stopping." >&2
  exit 1
fi

echo "== 1. UART0 on GPIO14/15"
if ! grep -q '^dtparam=uart0=on' "$CONFIG"; then
  sudo cp "$CONFIG" "$CONFIG.bak-hexapod"
  printf '\n# hexapod: servo board on GPIO14 (pin 8)\ndtparam=uart0=on\n' | sudo tee -a "$CONFIG" >/dev/null
  echo "   added dtparam=uart0=on (backup: $CONFIG.bak-hexapod)"
  NEED_REBOOT=1
else
  echo "   already on"
fi
# A console on ttyAMA0 would send kernel messages and a login prompt to the
# servo board. With enable_uart=1 (Ubuntu's default) the firmware turns
# console=serial0 into console=ttyAMA0, so both forms are removed. Login stays
# on tty1 and over ssh.
if grep -qE 'console=(serial0|ttyAMA0)' "$CMDLINE"; then
  sudo cp "$CMDLINE" "$CMDLINE.bak-hexapod"
  sudo sed -i -E 's/console=(serial0|ttyAMA0),[0-9]+ ?//g' "$CMDLINE"
  echo "   removed the serial console from cmdline.txt (backup: $CMDLINE.bak-hexapod)"
  NEED_REBOOT=1
fi
if [[ "$(systemctl is-enabled serial-getty@ttyAMA0.service 2>/dev/null)" != "masked" ]]; then
  sudo systemctl stop serial-getty@ttyAMA0.service 2>/dev/null || true
  sudo systemctl mask serial-getty@ttyAMA0.service
  echo "   masked serial-getty@ttyAMA0 (login prompt on the servo UART)"
fi

echo "== 2. udev rules"
sudo install -m 0644 "$REPO/rpi5_setup/99-hexapod.rules" /etc/udev/rules.d/99-hexapod.rules
sudo udevadm control --reload-rules
sudo udevadm trigger --subsystem-match=tty

echo "== 3. group dialout"
if ! id -nG "$USER" | grep -qw dialout; then
  sudo usermod -aG dialout "$USER"
  echo "   added $USER to dialout (log out and in, or reboot)"
  NEED_REBOOT=1
else
  echo "   already a member"
fi

if [[ $BUILD -eq 1 ]]; then
  echo "== 4. rosdep + build"
  # ROS's setup.bash reads unset variables, so -u is off while sourcing it.
  set +u
  # shellcheck disable=SC1091
  source /opt/ros/jazzy/setup.bash
  set -u
  sudo apt-get update
  sudo apt-get install -y python3-rosdep python3-colcon-common-extensions python3-serial python3-yaml
  [[ -f /etc/ros/rosdep/sources.list.d/20-default.list ]] || sudo rosdep init
  rosdep update
  cd "$REPO/ros2_ws"
  rosdep install --from-paths src --ignore-src -y --rosdistro jazzy
  # 2 workers: the RPi 5 runs out of RAM compiling everything at once.
  MAKEFLAGS="-j2" colcon build --symlink-install --parallel-workers 2 \
    --cmake-args -DCMAKE_BUILD_TYPE=Release -DPython3_EXECUTABLE=/usr/bin/python3
fi

echo
echo "== check"
ls -l /dev/hexapod_servo /dev/hexapod_imu 2>&1 | sed 's/^/   /'
if [[ $NEED_REBOOT -eq 1 ]]; then
  echo "Reboot now (sudo reboot), then run ./rpi5_setup/check_rpi5.sh"
else
  echo "Next: ./rpi5_setup/check_rpi5.sh"
fi
