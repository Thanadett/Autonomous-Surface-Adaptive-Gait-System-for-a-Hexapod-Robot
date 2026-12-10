#ifndef HEXAPOD_HARDWARE__SERIAL_PORT_HPP_
#define HEXAPOD_HARDWARE__SERIAL_PORT_HPP_

#include <string>

namespace hexapod_hardware
{

/// Minimal raw 8N1 POSIX serial port (write-only use: the servo board sends no feedback).
class SerialPort
{
public:
  SerialPort() = default;
  ~SerialPort();
  SerialPort(const SerialPort &) = delete;
  SerialPort & operator=(const SerialPort &) = delete;

  /// Throws std::runtime_error on failure. Supported bauds: 9600..921600.
  void open(const std::string & device, int baud);
  void close();
  bool is_open() const {return fd_ >= 0;}
  /// Writes all bytes (blocking). Throws std::runtime_error on failure.
  void write(const std::string & data);

private:
  int fd_ = -1;
};

}  // namespace hexapod_hardware

#endif  // HEXAPOD_HARDWARE__SERIAL_PORT_HPP_
