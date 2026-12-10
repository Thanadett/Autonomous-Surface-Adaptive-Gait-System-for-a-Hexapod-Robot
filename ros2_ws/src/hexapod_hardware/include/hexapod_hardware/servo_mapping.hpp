#ifndef HEXAPOD_HARDWARE__SERVO_MAPPING_HPP_
#define HEXAPOD_HARDWARE__SERVO_MAPPING_HPP_

// Joint angle <-> servo pulse mapping and the serial command format of the
// 24-channel servo board ("#<ch>P<us>...T<ms>\r\n"). No ROS here, so it can be
// unit-tested without a controller_manager (test/test_servo_mapping.cpp).

#include <string>
#include <vector>

namespace hexapod_hardware
{

/// One joint's calibration (config/calibration.yaml, written by servo_calibrate.py).
struct ServoCalibration
{
  int channel = -1;          // board channel number exactly as sent after '#'
  double center_us = 1500;   // pulse that puts the joint at the URDF zero pose
  int direction = 1;         // +1 or -1: sign of (pulse change) / (URDF angle change)
  double min_us = 500;       // never command outside [min_us, max_us]
  double max_us = 2500;
};

struct BoardSettings
{
  double us_per_rad = 2000.0 / 3.14159265358979323846;  // 180 deg servo over 500..2500 us
};

/// Reads config/calibration.yaml. Throws std::runtime_error naming the problem
/// (missing joint, duplicate channel, bad direction, center outside [min, max]).
void load_calibration(
  const std::string & path, const std::vector<std::string> & joint_names,
  BoardSettings & board, std::vector<ServoCalibration> & joints);

/// URDF joint angle (rad) -> pulse width (us), clamped to [min_us, max_us].
int angle_to_pulse(double angle_rad, const ServoCalibration & cal, const BoardSettings & board);

/// Inverse of angle_to_pulse (no clamping).
double pulse_to_angle(double pulse_us, const ServoCalibration & cal, const BoardSettings & board);

/// Moves `current` toward `target` by at most max_step (> 0).
double slew(double current, double target, double max_step);

/// Builds one board command line for the channels whose pulse differs from
/// `last_sent` (all channels when `force`). Updates `last_sent`. Returns "" when
/// nothing changed. Example: "#1P1500#2P1620T20\r\n".
std::string build_command(
  const std::vector<int> & channels, const std::vector<int> & pulses,
  std::vector<int> & last_sent, int move_time_ms, bool force);

}  // namespace hexapod_hardware

#endif  // HEXAPOD_HARDWARE__SERVO_MAPPING_HPP_
