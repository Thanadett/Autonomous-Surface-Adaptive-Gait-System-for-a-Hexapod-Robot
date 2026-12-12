// One-way serial bridge for the hexapod servo board, with rate matching.
//
//   laptop / RPi --USB--> ESP32 DevKitC (UART0) --GPIO25 TX--> servo board TTL RX
//
// hexapod_hardware/HexapodSystem writes "#<ch>P<us>...T<ms>\r\n" lines at
// 50 Hz to the port given as servo_port (here the DevKitC's /dev/ttyUSB*). The
// board's UART is set to 115200 in the RTrobot software (factory default 9600;
// a first attempt failed with "setting fail", set on 12 Dec 2026). At 115200
// one 18-channel line (~140 bytes) takes ~12 ms, inside the 20 ms control
// period, so each plugin line normally goes out whole. At a lower board baud
// (~B9600 for a board at factory default) walking traffic (up to ~7 kB/s)
// does not fit and byte-for-byte forwarding would queue seconds of lag, so
// this sketch:
//   - parses each line into the latest pulse per channel (newer values replace
//     older ones that were not yet sent: no queue, no growing lag),
//   - sends one merged line of the changed channels as soon as the previous
//     one has left the UART,
//   - sets T to that line's own transmit time (min 20 ms), so the servo moves
//     smoothly until the next line arrives; a larger T in the input (the
//     plugin's start-up T2000) is kept.
// Lines that do not parse as servo commands are forwarded unchanged.
//
// The system is open loop: wire only TX and GND (no 5 V from the board's TX can
// reach the 3.3 V ESP32). Grounds are NOT isolated.
#include <Arduino.h>

// GPIO25 is free on every DevKitC module (GPIO16/17, the usual UART2 pins, are
// taken by PSRAM on WROVER modules) and is not a boot strapping pin.
constexpr int kBoardTxPin = 25;
constexpr uint32_t kHostBaud = 115200;  // must match servo_port baud (hw_baud)
constexpr uint32_t kBoardBaudDefault = 115200;  // ~B9600 for a board at factory default
constexpr int kMaxChannel = 32;
constexpr size_t kLineMax = 512;
constexpr uint32_t kMinMoveMs = 20;

uint32_t board_baud = kBoardBaudDefault;

// Latest requested pulse per channel; 0 = nothing requested yet.
uint16_t wanted[kMaxChannel + 1] = {0};
uint16_t sent[kMaxChannel + 1] = {0};
uint32_t wanted_move_ms = 0;  // largest T seen since the last merged line

uint32_t uart_busy_until_us = 0;

char line[kLineMax];
size_t line_len = 0;
bool line_overflow = false;

uint32_t transmit_us(size_t bytes)
{
  return static_cast<uint32_t>((bytes * 10ULL * 1000000ULL) / board_baud);
}

void board_write(const char * data, size_t len)
{
  Serial2.write(reinterpret_cast<const uint8_t *>(data), len);
  const uint32_t now = micros();
  const uint32_t start =
    (static_cast<int32_t>(uart_busy_until_us - now) > 0) ? uart_busy_until_us : now;
  uart_busy_until_us = start + transmit_us(len);
}

// "~B<baud>" switches the board-side baud until the next reset (never forwarded).
void handle_control(const char * body)
{
  if (body[0] == 'B') {
    const long baud = atol(body + 1);
    if (baud >= 1200 && baud <= 1000000) {
      Serial2.flush();
      Serial2.updateBaudRate(static_cast<uint32_t>(baud));
      board_baud = static_cast<uint32_t>(baud);
      Serial.printf("board baud %ld\r\n", baud);
      return;
    }
  }
  Serial.printf("bad control '~%s'\r\n", body);
}

// Parses "#<ch>P<us>[#<ch>P<us>...]T<ms>" (T may also follow each pair).
// Returns false, changing nothing, if the line is not in that form.
bool parse_servo_line(const char * s)
{
  uint16_t pulses[kMaxChannel + 1] = {0};
  uint32_t move_ms = 0;
  bool any = false;
  while (*s) {
    if (*s == '#') {
      char * end;
      const long ch = strtol(s + 1, &end, 10);
      if (end == s + 1 || *end != 'P' || ch < 0 || ch > kMaxChannel) {
        return false;
      }
      s = end + 1;
      const long us = strtol(s, &end, 10);
      if (end == s || us < 500 || us > 2500) {
        return false;
      }
      pulses[ch] = static_cast<uint16_t>(us);
      any = true;
      s = end;
    } else if (*s == 'T') {
      char * end;
      const long ms = strtol(s + 1, &end, 10);
      if (end == s + 1 || ms < 0) {
        return false;
      }
      move_ms = max(move_ms, static_cast<uint32_t>(ms));
      s = end;
    } else {
      return false;
    }
  }
  if (!any) {
    return false;
  }
  for (int ch = 0; ch <= kMaxChannel; ++ch) {
    if (pulses[ch] != 0) {
      wanted[ch] = pulses[ch];
    }
  }
  wanted_move_ms = max(wanted_move_ms, move_ms);
  return true;
}

void handle_line()
{
  line[line_len] = '\0';
  if (line_len == 0 || line_overflow) {
    return;
  }
  if (line[0] == '~') {
    handle_control(line + 1);
    return;
  }
  if (!parse_servo_line(line)) {
    board_write(line, line_len);  // not a servo command: pass through unchanged
    board_write("\r\n", 2);
  }
}

void send_merged()
{
  if (static_cast<int32_t>(uart_busy_until_us - micros()) > 0) {
    return;  // previous line still leaving the UART
  }
  char out[kLineMax];
  size_t n = 0;
  for (int ch = 0; ch <= kMaxChannel; ++ch) {
    if (wanted[ch] != 0 && wanted[ch] != sent[ch]) {
      n += snprintf(out + n, sizeof(out) - n, "#%dP%u", ch, wanted[ch]);
    }
  }
  if (n == 0) {
    return;
  }
  // Estimate the full line (with "T<ms>\r\n", <= 7 more bytes) for T.
  const uint32_t line_ms = (transmit_us(n + 7) + 999) / 1000;
  const uint32_t move_ms = max(max(line_ms, kMinMoveMs), wanted_move_ms);
  n += snprintf(out + n, sizeof(out) - n, "T%lu\r\n", static_cast<unsigned long>(move_ms));
  board_write(out, n);
  for (int ch = 0; ch <= kMaxChannel; ++ch) {
    if (wanted[ch] != 0) {
      sent[ch] = wanted[ch];
    }
  }
  wanted_move_ms = 0;
}

void setup()
{
  Serial.setRxBufferSize(2048);  // before begin(): absorbs host bursts
  Serial.begin(kHostBaud);
  Serial2.setTxBufferSize(1024);
  Serial2.begin(board_baud, SERIAL_8N1, -1, kBoardTxPin);  // RX not used
  // Goes back to the host only (the plugin never reads it). Seeing this line
  // when the port is opened means the ESP32 was reset by DTR/RTS (README).
  Serial.printf("esp32_servo_bridge ready (board %lu baud, merged)\r\n",
    static_cast<unsigned long>(board_baud));
}

void loop()
{
  while (Serial.available() > 0) {
    const char c = static_cast<char>(Serial.read());
    if (c == '\r' || c == '\n') {
      handle_line();
      line_len = 0;
      line_overflow = false;
    } else if (line_len < kLineMax - 1) {
      line[line_len++] = c;
    } else {
      line_overflow = true;  // drop over-long lines rather than send half of one
    }
  }
  send_merged();
}
