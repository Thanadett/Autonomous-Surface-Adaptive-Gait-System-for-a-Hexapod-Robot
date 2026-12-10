#include "hexapod_hardware/hexapod_system.hpp"

#include <algorithm>
#include <cmath>
#include <limits>
#include <stdexcept>

#include "hardware_interface/types/hardware_interface_type_values.hpp"
#include "pluginlib/class_list_macros.hpp"

// export_state_interfaces()/export_command_interfaces() with component-owned
// storage are deprecated in newer Jazzy releases but work in every Jazzy
// release; keep them for compatibility with older RPi installs.
#pragma GCC diagnostic ignored "-Wdeprecated-declarations"

namespace hexapod_hardware
{

using CallbackReturn = rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn;
using hardware_interface::return_type;

#ifdef HEXAPOD_HW_PARAMS_API
CallbackReturn HexapodSystem::on_init(
  const hardware_interface::HardwareComponentInterfaceParams & params)
{
  if (SystemInterface::on_init(params) != CallbackReturn::SUCCESS) {
    return CallbackReturn::ERROR;
  }
  return init_from_info();
}
#else
CallbackReturn HexapodSystem::on_init(const hardware_interface::HardwareInfo & info)
{
  if (SystemInterface::on_init(info) != CallbackReturn::SUCCESS) {
    return CallbackReturn::ERROR;
  }
  return init_from_info();
}
#endif

std::string HexapodSystem::param(const std::string & name, const std::string & fallback) const
{
  const auto it = info_.hardware_parameters.find(name);
  return it == info_.hardware_parameters.end() || it->second.empty() ? fallback : it->second;
}

CallbackReturn HexapodSystem::init_from_info()
{
  try {
    device_ = param("port", "/dev/ttyUSB0");
    baud_ = std::stoi(param("baud", "115200"));
    max_velocity_ = std::stod(param("max_velocity_rad_s", "1.5"));
    move_time_ms_ = std::stoi(param("move_time_ms", "20"));
    startup_move_ms_ = std::stoi(param("startup_move_ms", "2000"));
    if (!(max_velocity_ > 0.0)) {
      throw std::runtime_error("max_velocity_rad_s must be positive");
    }

    std::vector<std::string> names;
    lower_.clear();
    upper_.clear();
    initial_.clear();
    for (const auto & joint : info_.joints) {
      if (joint.command_interfaces.size() != 1 ||
        joint.command_interfaces[0].name != hardware_interface::HW_IF_POSITION)
      {
        throw std::runtime_error("joint '" + joint.name + "' needs exactly one position command");
      }
      const auto & ci = joint.command_interfaces[0];
      names.push_back(joint.name);
      lower_.push_back(ci.min.empty() ? -M_PI_2 : std::stod(ci.min));
      upper_.push_back(ci.max.empty() ? M_PI_2 : std::stod(ci.max));
      double init = 0.0;
      for (const auto & si : joint.state_interfaces) {
        if (si.name == hardware_interface::HW_IF_POSITION && !si.initial_value.empty()) {
          init = std::stod(si.initial_value);
        }
      }
      initial_.push_back(std::clamp(init, lower_.back(), upper_.back()));
    }

    const std::string cal_file = param("calibration_file", "");
    if (cal_file.empty()) {
      throw std::runtime_error("hardware parameter 'calibration_file' is not set");
    }
    load_calibration(cal_file, names, board_, cal_);
    channels_.clear();
    for (const auto & c : cal_) {
      channels_.push_back(c.channel);
    }
    RCLCPP_INFO(
      logger_, "Loaded calibration for %zu joints from %s", cal_.size(), cal_file.c_str());
  } catch (const std::exception & e) {
    RCLCPP_FATAL(logger_, "HexapodSystem init failed: %s", e.what());
    return CallbackReturn::ERROR;
  }

  const size_t n = info_.joints.size();
  cmd_pos_.assign(n, std::numeric_limits<double>::quiet_NaN());
  sent_pos_ = initial_;
  state_vel_.assign(n, 0.0);
  last_pulses_.assign(n, -1);
  return CallbackReturn::SUCCESS;
}

std::vector<hardware_interface::StateInterface> HexapodSystem::export_state_interfaces()
{
  std::vector<hardware_interface::StateInterface> out;
  for (size_t i = 0; i < info_.joints.size(); ++i) {
    out.emplace_back(info_.joints[i].name, hardware_interface::HW_IF_POSITION, &sent_pos_[i]);
    out.emplace_back(info_.joints[i].name, hardware_interface::HW_IF_VELOCITY, &state_vel_[i]);
  }
  return out;
}

std::vector<hardware_interface::CommandInterface> HexapodSystem::export_command_interfaces()
{
  std::vector<hardware_interface::CommandInterface> out;
  for (size_t i = 0; i < info_.joints.size(); ++i) {
    out.emplace_back(info_.joints[i].name, hardware_interface::HW_IF_POSITION, &cmd_pos_[i]);
  }
  return out;
}

CallbackReturn HexapodSystem::on_configure(const rclcpp_lifecycle::State &)
{
  try {
    port_.open(device_, baud_);
  } catch (const std::exception & e) {
    RCLCPP_FATAL(logger_, "%s", e.what());
    return CallbackReturn::ERROR;
  }
  RCLCPP_INFO(logger_, "Servo board on %s @ %d baud", device_.c_str(), baud_);
  return CallbackReturn::SUCCESS;
}

CallbackReturn HexapodSystem::on_cleanup(const rclcpp_lifecycle::State &)
{
  port_.close();
  return CallbackReturn::SUCCESS;
}

std::vector<int> HexapodSystem::pulses_for(const std::vector<double> & angles) const
{
  std::vector<int> pulses(angles.size());
  for (size_t i = 0; i < angles.size(); ++i) {
    pulses[i] = angle_to_pulse(angles[i], cal_[i], board_);
  }
  return pulses;
}

CallbackReturn HexapodSystem::on_activate(const rclcpp_lifecycle::State &)
{
  // Move every servo to the initial pose slowly. The board does not know where
  // a servo is after power-up, so the very first move may still be fast on
  // some boards: power the servos with the legs near the initial pose.
  sent_pos_ = initial_;
  std::fill(state_vel_.begin(), state_vel_.end(), 0.0);
  cmd_pos_ = initial_;
  try {
    port_.write(build_command(channels_, pulses_for(sent_pos_), last_pulses_,
      startup_move_ms_, true));
  } catch (const std::exception & e) {
    RCLCPP_FATAL(logger_, "%s", e.what());
    return CallbackReturn::ERROR;
  }
  hold_until_ = std::chrono::steady_clock::now() + std::chrono::milliseconds(startup_move_ms_);
  RCLCPP_INFO(
    logger_, "Activated: moving to the initial pose over %d ms, slew limit %.2f rad/s",
    startup_move_ms_, max_velocity_);
  return CallbackReturn::SUCCESS;
}

CallbackReturn HexapodSystem::on_deactivate(const rclcpp_lifecycle::State &)
{
  // Stop sending; the board keeps the last pulses so the robot holds its pose.
  std::fill(state_vel_.begin(), state_vel_.end(), 0.0);
  RCLCPP_INFO(logger_, "Deactivated: servos hold their last position");
  return CallbackReturn::SUCCESS;
}

return_type HexapodSystem::read(const rclcpp::Time &, const rclcpp::Duration &)
{
  // No feedback from the board: sent_pos_/state_vel_ are updated in write().
  return return_type::OK;
}

return_type HexapodSystem::write(const rclcpp::Time &, const rclcpp::Duration & period)
{
  if (std::chrono::steady_clock::now() < hold_until_) {
    std::fill(state_vel_.begin(), state_vel_.end(), 0.0);
    return return_type::OK;
  }
  double dt = period.seconds();
  if (!(dt > 0.0) || dt > 0.2) {
    dt = 0.02;
  }
  const double max_step = max_velocity_ * dt;
  for (size_t i = 0; i < sent_pos_.size(); ++i) {
    const double target = std::isfinite(cmd_pos_[i]) ?
      std::clamp(cmd_pos_[i], lower_[i], upper_[i]) : sent_pos_[i];
    const double next = slew(sent_pos_[i], target, max_step);
    state_vel_[i] = (next - sent_pos_[i]) / dt;
    sent_pos_[i] = next;
  }
  try {
    const std::string line =
      build_command(channels_, pulses_for(sent_pos_), last_pulses_, move_time_ms_, false);
    if (!line.empty()) {
      port_.write(line);
    }
  } catch (const std::exception & e) {
    RCLCPP_ERROR(logger_, "%s", e.what());
    return return_type::ERROR;
  }
  return return_type::OK;
}

}  // namespace hexapod_hardware

PLUGINLIB_EXPORT_CLASS(hexapod_hardware::HexapodSystem, hardware_interface::SystemInterface)
