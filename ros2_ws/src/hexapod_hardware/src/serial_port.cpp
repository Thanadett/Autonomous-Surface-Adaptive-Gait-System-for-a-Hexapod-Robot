#include "hexapod_hardware/serial_port.hpp"

#include <fcntl.h>
#include <termios.h>
#include <unistd.h>

#include <cerrno>
#include <cstring>
#include <stdexcept>

namespace hexapod_hardware
{

namespace
{
speed_t to_speed(int baud)
{
  switch (baud) {
    case 9600: return B9600;
    case 19200: return B19200;
    case 38400: return B38400;
    case 57600: return B57600;
    case 115200: return B115200;
    case 230400: return B230400;
    case 460800: return B460800;
    case 921600: return B921600;
    default: throw std::runtime_error("unsupported baud rate " + std::to_string(baud));
  }
}
}  // namespace

SerialPort::~SerialPort() {close();}

void SerialPort::open(const std::string & device, int baud)
{
  close();
  const speed_t speed = to_speed(baud);
  fd_ = ::open(device.c_str(), O_RDWR | O_NOCTTY | O_CLOEXEC);
  if (fd_ < 0) {
    throw std::runtime_error("cannot open " + device + ": " + std::strerror(errno));
  }
  termios tty{};
  if (tcgetattr(fd_, &tty) != 0) {
    const std::string err = std::strerror(errno);
    close();
    throw std::runtime_error("tcgetattr " + device + ": " + err);
  }
  cfmakeraw(&tty);
  cfsetispeed(&tty, speed);
  cfsetospeed(&tty, speed);
  tty.c_cflag |= (CLOCAL | CREAD);
  tty.c_cflag &= ~(CSTOPB | CRTSCTS);
  tty.c_cc[VMIN] = 0;
  tty.c_cc[VTIME] = 0;
  if (tcsetattr(fd_, TCSANOW, &tty) != 0) {
    const std::string err = std::strerror(errno);
    close();
    throw std::runtime_error("tcsetattr " + device + ": " + err);
  }
  tcflush(fd_, TCIOFLUSH);
}

void SerialPort::close()
{
  if (fd_ >= 0) {
    ::close(fd_);
    fd_ = -1;
  }
}

void SerialPort::write(const std::string & data)
{
  if (fd_ < 0) {
    throw std::runtime_error("serial port is not open");
  }
  size_t done = 0;
  while (done < data.size()) {
    const ssize_t n = ::write(fd_, data.data() + done, data.size() - done);
    if (n < 0) {
      if (errno == EINTR || errno == EAGAIN) {
        continue;
      }
      throw std::runtime_error(std::string("serial write: ") + std::strerror(errno));
    }
    done += static_cast<size_t>(n);
  }
}

}  // namespace hexapod_hardware
