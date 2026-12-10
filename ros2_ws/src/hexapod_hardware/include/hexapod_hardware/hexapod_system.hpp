#ifndef HEXAPOD_HARDWARE__HEXAPOD_SYSTEM_HPP_
#define HEXAPOD_HARDWARE__HEXAPOD_SYSTEM_HPP_

// ros2_control SystemInterface for the real robot: 18 hobby servos (TD-8135MG,
// 180 deg) driven open-loop through the 24-channel servo board over UART
// ("#<ch>P<us>T<ms>\r\n", 115200 baud).
//
// Exposes the same 18 position command / position+velocity state interfaces as
// Gazebo's GazeboSimSystem, so joint_trajectory_controller and locomotion_node
// run unchanged. The board gives no position feedback: the position state is
// the last angle actually sent (after joint-limit clamping and slew limiting),
// not a measurement.
//
// Safety behaviour:
//  * calibration.yaml must name every joint (channel, center_us, direction,
//    min/max_us) or on_init fails -- no guessed defaults reach a motor;
//  * every command is clamped to the URDF joint limits and the per-joint pulse
//    range, then slew-limited to max_velocity_rad_s, so a jump in the commanded
//    trajectory (e.g. locomotion_node's first point) is spread over time;
//  * on_activate sends the initial pose once with a long move time
//    (startup_move_ms) and ignores commands until that move has finished;
//  * when commands stop arriving the board keeps the last pulse (servos hold,
//    they do not go limp). Foot limit switches and the e-stop input are not
//    wired yet.
//
// URDF <hardware> parameters (hexapod.ros2_control.xacro): port, baud,
// calibration_file, max_velocity_rad_s, move_time_ms, startup_move_ms.

#include <chrono>
#include <string>
#include <vector>

#include "hardware_interface/system_interface.hpp"
#include "hardware_interface/types/hardware_interface_return_values.hpp"
#include "hexapod_hardware/serial_port.hpp"
#include "hexapod_hardware/servo_mapping.hpp"
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_lifecycle/state.hpp"

#if __has_include(<hardware_interface/types/hardware_component_interface_params.hpp>)
#define HEXAPOD_HW_PARAMS_API 1
#include "hardware_interface/types/hardware_component_interface_params.hpp"
#endif

namespace hexapod_hardware
{

class HexapodSystem : public hardware_interface::SystemInterface
{
public:
#ifdef HEXAPOD_HW_PARAMS_API
  CallbackReturn on_init(const hardware_interface::HardwareComponentInterfaceParams & params)
  override;
#else
  CallbackReturn on_init(const hardware_interface::HardwareInfo & info) override;
#endif
  std::vector<hardware_interface::StateInterface> export_state_interfaces() override;
  std::vector<hardware_interface::CommandInterface> export_command_interfaces() override;

  CallbackReturn on_configure(const rclcpp_lifecycle::State & previous_state) override;
  CallbackReturn on_cleanup(const rclcpp_lifecycle::State & previous_state) override;
  CallbackReturn on_activate(const rclcpp_lifecycle::State & previous_state) override;
  CallbackReturn on_deactivate(const rclcpp_lifecycle::State & previous_state) override;

  hardware_interface::return_type read(
    const rclcpp::Time & time, const rclcpp::Duration & period) override;
  hardware_interface::return_type write(
    const rclcpp::Time & time, const rclcpp::Duration & period) override;

private:
  CallbackReturn init_from_info();
  std::string param(const std::string & name, const std::string & fallback) const;
  std::vector<int> pulses_for(const std::vector<double> & angles) const;

  rclcpp::Logger logger_ = rclcpp::get_logger("HexapodSystem");
  SerialPort port_;
  std::string device_;
  int baud_ = 115200;
  double max_velocity_ = 1.5;   // rad/s
  int move_time_ms_ = 20;
  int startup_move_ms_ = 2000;

  BoardSettings board_;
  std::vector<ServoCalibration> cal_;
  std::vector<int> channels_;
  std::vector<double> lower_, upper_, initial_;

  std::vector<double> cmd_pos_;     // written by the controller
  std::vector<double> sent_pos_;    // angle last sent to the board (= position state)
  std::vector<double> state_vel_;
  std::vector<int> last_pulses_;
  std::chrono::steady_clock::time_point hold_until_;
};

}  // namespace hexapod_hardware

#endif  // HEXAPOD_HARDWARE__HEXAPOD_SYSTEM_HPP_
