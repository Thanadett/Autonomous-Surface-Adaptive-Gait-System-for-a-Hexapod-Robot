#include <gtest/gtest.h>

#include <cmath>
#include <cstdio>
#include <fstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "hexapod_hardware/servo_mapping.hpp"

using hexapod_hardware::BoardSettings;
using hexapod_hardware::ServoCalibration;

namespace
{
std::string write_temp(const std::string & text)
{
  char name[] = "/tmp/hexapod_cal_XXXXXX";
  const int fd = mkstemp(name);
  EXPECT_GE(fd, 0);
  close(fd);
  std::ofstream(name) << text;
  return name;
}
}  // namespace

TEST(ServoMapping, CenterAndDirection)
{
  BoardSettings board;
  ServoCalibration cal;
  cal.center_us = 1520;
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(0.0, cal, board), 1520);
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(M_PI_2, cal, board), 2520 > 2500 ? 2500 : 2520);
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(M_PI_4, cal, board), 2020);
  cal.direction = -1;
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(M_PI_4, cal, board), 1020);
  EXPECT_NEAR(hexapod_hardware::pulse_to_angle(1020, cal, board), M_PI_4, 1e-9);
}

TEST(ServoMapping, ClampsToPulseRange)
{
  BoardSettings board;
  ServoCalibration cal;
  cal.min_us = 900;
  cal.max_us = 2100;
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(3.0, cal, board), 2100);
  EXPECT_EQ(hexapod_hardware::angle_to_pulse(-3.0, cal, board), 900);
}

TEST(ServoMapping, Slew)
{
  EXPECT_DOUBLE_EQ(hexapod_hardware::slew(0.0, 1.0, 0.1), 0.1);
  EXPECT_DOUBLE_EQ(hexapod_hardware::slew(0.0, -1.0, 0.1), -0.1);
  EXPECT_DOUBLE_EQ(hexapod_hardware::slew(0.0, 0.05, 0.1), 0.05);
}

TEST(ServoMapping, CommandOnlyChangedChannels)
{
  std::vector<int> last(3, -1);
  EXPECT_EQ(
    hexapod_hardware::build_command({1, 2, 17}, {1500, 1600, 1700}, last, 20, false),
    "#1P1500#2P1600#17P1700T20\r\n");
  EXPECT_EQ(hexapod_hardware::build_command({1, 2, 17}, {1500, 1600, 1700}, last, 20, false), "");
  EXPECT_EQ(
    hexapod_hardware::build_command({1, 2, 17}, {1500, 1610, 1700}, last, 20, false),
    "#2P1610T20\r\n");
  EXPECT_EQ(
    hexapod_hardware::build_command({1, 2, 17}, {1500, 1610, 1700}, last, 2000, true),
    "#1P1500#2P1610#17P1700T2000\r\n");
}

TEST(ServoMapping, LoadCalibration)
{
  const auto path = write_temp(
    "board: {us_per_rad: 600.0}\n"
    "joints:\n"
    "  a: {channel: 1, center_us: 1480, direction: -1, min_us: 600, max_us: 2400}\n"
    "  b: {channel: 2}\n");
  BoardSettings board;
  std::vector<ServoCalibration> cal;
  hexapod_hardware::load_calibration(path, {"a", "b"}, board, cal);
  EXPECT_DOUBLE_EQ(board.us_per_rad, 600.0);
  ASSERT_EQ(cal.size(), 2u);
  EXPECT_EQ(cal[0].channel, 1);
  EXPECT_EQ(cal[0].direction, -1);
  EXPECT_DOUBLE_EQ(cal[0].center_us, 1480);
  EXPECT_EQ(cal[1].channel, 2);
  EXPECT_DOUBLE_EQ(cal[1].center_us, 1500);
  std::remove(path.c_str());
}

TEST(ServoMapping, RejectsBadCalibration)
{
  BoardSettings board;
  std::vector<ServoCalibration> cal;
  const auto missing = write_temp("joints:\n  a: {channel: 1}\n");
  EXPECT_THROW(
    hexapod_hardware::load_calibration(missing, {"a", "b"}, board, cal), std::runtime_error);
  const auto dup = write_temp("joints:\n  a: {channel: 1}\n  b: {channel: 1}\n");
  EXPECT_THROW(
    hexapod_hardware::load_calibration(dup, {"a", "b"}, board, cal), std::runtime_error);
  const auto empty = write_temp("joints: {}\n");
  EXPECT_THROW(
    hexapod_hardware::load_calibration(empty, {"a"}, board, cal), std::runtime_error);
  const auto bad_dir = write_temp("joints:\n  a: {channel: 1, direction: 2}\n");
  EXPECT_THROW(
    hexapod_hardware::load_calibration(bad_dir, {"a"}, board, cal), std::runtime_error);
  for (const auto & p : {missing, dup, empty, bad_dir}) {
    std::remove(p.c_str());
  }
}
