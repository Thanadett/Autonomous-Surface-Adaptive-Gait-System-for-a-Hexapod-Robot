# hexapod_hardware -- real robot (P6, first stage: manual control)

`hexapod_hardware/HexapodSystem` is the ros2_control `SystemInterface` for the
real robot. It exposes the same 18 position command / position+velocity state
interfaces as Gazebo's `GazeboSimSystem`, so `joint_trajectory_controller` and
`locomotion_node` run unchanged.

## Hardware (December 2026)

| Part | Status |
|---|---|
| Host: development laptop first, RPi5 later (both Ubuntu 24.04 + ROS 2 Jazzy) | the boards plug in over USB; the stack runs unchanged on either |
| 24-channel servo board V3.0 (UART, PS-2 port) | in use: `#<ch>P<us>...T<ms>\r\n`, 115200 baud, open loop (no position feedback) |
| 18 x TD-8135MG (180 deg) | in use: 500-2500 us over 180 deg |
| Pico 2W + 10-DOF IMU (ICM20948 + LPS22HB) | in use, optional (`use_imu:=true`) |
| Xbox gamepad | in use: `joy_node` + `hexapod_locomotion teleop_joy` |
| Intel RealSense D435i | on hand, not wired into the stack yet (P2 perception) |
| Foot limit switches, e-stop input | not fitted yet |

## How it drives the servos

- Angle to pulse: `us = center_us + direction * q * us_per_rad`. `us_per_rad`
  defaults to 2000/pi (180 deg servo). `q` is clamped to the URDF joint limits
  and the pulse is clamped to the joint's `[min_us, max_us]`.
- Every cycle (50 Hz, `controllers_real.yaml`), one line holds the channels
  whose pulse changed, with `T20`. The worst case is about 150 bytes, roughly
  13 ms at 115200 baud.
- Slew limit: each joint moves at most `max_velocity_rad_s` (launch argument
  `max_velocity`, default 2.0 rad/s). A jump in the commanded trajectory is
  spread out instead of being sent to the servo at once. When you walk faster,
  the gait asks for up to about 3.3 rad/s, so raise this limit only once the
  robot behaves.
- Start-up: `on_activate` sends the initial pose (URDF zero: coxa radial,
  femur horizontal, tibia straight down) once with `T2000`, and ignores
  commands for those 2 s. The board cannot know where a servo is after
  power-up, so that first move can still be fast. **Power the servos with the
  legs near the zero pose and the robot on a stand.**
- No feedback: the `position` state is the last angle sent, not a measurement.
- When commands stop (node killed, deactivate), the board keeps the last
  pulses, so the servos hold their position and do not go limp. The only
  emergency stop right now is the servo power switch.

## 1. Wiring and power

- Servo power: 6.0 V (3S LiPo -> regulators, decided Sep 2026), separate from
  the RPi. TD-8135MG stall current is about 3.2 A each at 6 V, so 18 servos
  can draw up to about 58 A worst case. Walking draws far less, but size the
  regulators and wiring for high peaks. Use a common ground with the board's logic
  side. Keep the switch within reach.
- Host: the laptop for the first tests, the RPi5 later (its own 5 V / 5 A supply).
- Board UART: USB to the host, usually `/dev/ttyUSB0`. Pico: `/dev/ttyACM0`.
  A udev rule with fixed names (e.g. `/dev/hexapod_servo`, `/dev/hexapod_imu`)
  stops the two from swapping. Your user must be in the `dialout` group.

## 2. Calibrate (robot on a stand)

```bash
ros2 run hexapod_hardware servo_calibrate.py --port /dev/ttyUSB0
```

For each of the 18 joints (`j <n>` selects, `list` shows progress):

1. `raw <ch> 1500` on each channel to find which joint it drives, then `ch <n>`.
2. Use `+10` / `-10` (or `+1` / `-1`) until the joint is at the URDF zero pose.
   That value is `center_us`.
3. Run `t 10`. The joint must turn the same way as +10 deg in RViz
   (`ros2 launch hexapod_description display.launch.py`). If it does not, run
   `dir`. Femur + means the knee goes up. The `front_right_tibia_link` frame is
   rotated 180 deg about X in the CAD export (`hexapod_description/urdf/feet.xacro`),
   so check that joint carefully.
4. Optional: `min <us>` / `max <us>` set the joint's mechanical stops.
5. `save`. With `--symlink-install` this writes `src/hexapod_hardware/config/calibration.yaml`.
   The launch reads it from there by default.

`HexapodSystem` refuses to start until every joint has an entry. This keeps
guessed numbers from reaching the motors.

## 3. Run

```bash
# robot on a stand first, then on the ground
ros2 launch hexapod_bringup real.launch.py use_rviz:=true       # laptop: servo board + locomotion + gamepad + RViz
ros2 launch hexapod_bringup real.launch.py use_imu:=true        # + Pico IMU -> /state/attitude
ros2 launch hexapod_bringup real.launch.py servo_port:=/dev/ttyUSB1 max_velocity:=1.0
```

Gamepad: **hold LB** to move. Left stick moves and strafes, the right stick
turns, D-pad left/right sets the speed (starts at 30 %), D-pad up/down sets the
body height, RB cycles tripod -> ripple -> wave, and A/B/X play the
bow/wave/sway gestures. If an axis or button is wrong, check
`ros2 topic echo /joy` and override the `teleop_joy` parameters (`axis_*`,
`scale_*`, `*_button`). The keyboard teleop also works:
`ros2 run hexapod_locomotion teleop_keyboard` with `use_joy:=false`.

## Files

| File | Purpose |
|---|---|
| `src/hexapod_system.cpp` | the ros2_control plugin |
| `src/servo_mapping.cpp` | pulse mapping, calibration loading, command format (no ROS; `test/test_servo_mapping.cpp`) |
| `src/serial_port.cpp` | raw termios serial port |
| `scripts/servo_calibrate.py` | interactive calibration -> `config/calibration.yaml` |
| `scripts/pico_imu_node.py`, `pico_stream.py` | Pico IMU over USB -> `/imu/data_raw` (copied from `pico_imu_test/`) |

## Not done yet

Foot limit switches (`<leg>/contact` state interfaces, `FootContacts`), an
e-stop input, and a bench test of the TD-8135MG torque/speed at 6.0 V (the
simulation uses values interpolated between the 4.8 V and 8.4 V datasheet points,
see `hexapod_description/urdf/hexapod_params.xacro`).
