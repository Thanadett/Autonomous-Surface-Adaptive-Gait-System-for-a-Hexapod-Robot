cmake_minimum_required(VERSION 3.8)
project(hexapod_hardware)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(ament_cmake REQUIRED)
find_package(hardware_interface REQUIRED)
find_package(pluginlib REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_lifecycle REQUIRED)
find_package(yaml-cpp REQUIRED)

# ROS-free part (pulse mapping, command format, serial port): unit-tested on its own.
add_library(hexapod_servo_core STATIC src/servo_mapping.cpp src/serial_port.cpp)
set_target_properties(hexapod_servo_core PROPERTIES POSITION_INDEPENDENT_CODE ON)
target_include_directories(hexapod_servo_core PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>)
target_link_libraries(hexapod_servo_core PUBLIC yaml-cpp)

add_library(hexapod_hardware SHARED src/hexapod_system.cpp)
target_link_libraries(hexapod_hardware PUBLIC
  hexapod_servo_core
  hardware_interface::hardware_interface
  pluginlib::pluginlib
  rclcpp::rclcpp
  rclcpp_lifecycle::rclcpp_lifecycle)

pluginlib_export_plugin_description_file(hardware_interface hexapod_hardware.xml)

install(TARGETS hexapod_hardware hexapod_servo_core
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin)
install(DIRECTORY include/ DESTINATION include)
install(DIRECTORY config DESTINATION share/${PROJECT_NAME})
install(PROGRAMS
  scripts/servo_calibrate.py
  scripts/pico_imu_node.py
  DESTINATION lib/${PROJECT_NAME})
install(FILES scripts/pico_stream.py DESTINATION lib/${PROJECT_NAME})

if(BUILD_TESTING)
  find_package(ament_cmake_gtest REQUIRED)
  ament_add_gtest(test_servo_mapping test/test_servo_mapping.cpp)
  target_link_libraries(test_servo_mapping hexapod_servo_core)
endif()

ament_export_include_directories(include)
ament_export_libraries(hexapod_hardware)
ament_export_dependencies(hardware_interface pluginlib rclcpp rclcpp_lifecycle)
ament_package()
