#include "hexapod_hardware/servo_mapping.hpp"

#include <yaml-cpp/yaml.h>

#include <algorithm>
#include <cmath>
#include <set>
#include <stdexcept>

namespace hexapod_hardware
{

void load_calibration(
  const std::string & path, const std::vector<std::string> & joint_names,
  BoardSettings & board, std::vector<ServoCalibration> & joints)
{
  YAML::Node root;
  try {
    root = YAML::LoadFile(path);
  } catch (const std::exception & e) {
    throw std::runtime_error("cannot read calibration file '" + path + "': " + e.what());
  }
  if (root["board"] && root["board"]["us_per_rad"]) {
    board.us_per_rad = root["board"]["us_per_rad"].as<double>();
    if (!(board.us_per_rad > 0.0)) {
      throw std::runtime_error("board.us_per_rad must be positive");
    }
  }
  const YAML::Node table = root["joints"];
  if (!table || !table.IsMap()) {
    throw std::runtime_error(
            "'" + path + "' has no 'joints' map -- run servo_calibrate.py first");
  }

  joints.clear();
  std::set<int> used_channels;
  for (const auto & name : joint_names) {
    const YAML::Node entry = table[name];
    if (!entry) {
      throw std::runtime_error("joint '" + name + "' is not calibrated in '" + path + "'");
    }
    ServoCalibration cal;
    if (!entry["channel"]) {
      throw std::runtime_error("joint '" + name + "' has no channel");
    }
    cal.channel = entry["channel"].as<int>();
    if (entry["center_us"]) {cal.center_us = entry["center_us"].as<double>();}
    if (entry["direction"]) {cal.direction = entry["direction"].as<int>();}
    if (entry["min_us"]) {cal.min_us = entry["min_us"].as<double>();}
    if (entry["max_us"]) {cal.max_us = entry["max_us"].as<double>();}

    if (cal.channel < 0) {
      throw std::runtime_error("joint '" + name + "': channel must be >= 0");
    }
    if (!used_channels.insert(cal.channel).second) {
      throw std::runtime_error(
              "joint '" + name + "': channel " + std::to_string(cal.channel) +
              " is used twice");
    }
    if (cal.direction != 1 && cal.direction != -1) {
      throw std::runtime_error("joint '" + name + "': direction must be 1 or -1");
    }
    if (!(cal.min_us < cal.max_us) || cal.center_us < cal.min_us || cal.center_us > cal.max_us) {
      throw std::runtime_error(
              "joint '" + name + "': need min_us < max_us and center_us inside them");
    }
    joints.push_back(cal);
  }
}

int angle_to_pulse(double angle_rad, const ServoCalibration & cal, const BoardSettings & board)
{
  const double us = cal.center_us + cal.direction * angle_rad * board.us_per_rad;
  return static_cast<int>(std::lround(std::clamp(us, cal.min_us, cal.max_us)));
}

double pulse_to_angle(double pulse_us, const ServoCalibration & cal, const BoardSettings & board)
{
  return (pulse_us - cal.center_us) / (cal.direction * board.us_per_rad);
}

double slew(double current, double target, double max_step)
{
  return current + std::clamp(target - current, -max_step, max_step);
}

std::string build_command(
  const std::vector<int> & channels, const std::vector<int> & pulses,
  std::vector<int> & last_sent, int move_time_ms, bool force)
{
  std::string line;
  for (size_t i = 0; i < channels.size(); ++i) {
    if (force || pulses[i] != last_sent[i]) {
      line += "#" + std::to_string(channels[i]) + "P" + std::to_string(pulses[i]);
      last_sent[i] = pulses[i];
    }
  }
  if (line.empty()) {
    return line;
  }
  return line + "T" + std::to_string(std::max(0, move_time_ms)) + "\r\n";
}

}  // namespace hexapod_hardware
