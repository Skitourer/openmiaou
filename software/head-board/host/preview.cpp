/// Head program without the board: reads messages on its input, writes each eye picture.
///
/// Every message gives one picture of 240 x 240 pixels, RGB565 with the low byte first.

#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <vector>

#include "head_core/eye.hpp"
#include "head_core/face_guard.hpp"
#include "head_core/protocol.hpp"

#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace {

std::uint32_t milliseconds() {
  using std::chrono::steady_clock;
  static const auto start = steady_clock::now();
  const auto elapsed = steady_clock::now() - start;
  return static_cast<std::uint32_t>(
      std::chrono::duration_cast<std::chrono::milliseconds>(elapsed).count());
}

std::vector<std::uint8_t> draw(const head_core::Face& face) {
  std::vector<std::uint8_t> picture;
  picture.reserve(static_cast<std::size_t>(head_core::kEyeSize) * head_core::kEyeSize * 2);
  std::array<std::uint16_t, head_core::kEyeSize> pixels{};
  for (int line = 0; line < head_core::kEyeSize; ++line) {
    head_core::draw_eye_line(face, line, pixels);
    for (const std::uint16_t pixel : pixels) {
      picture.push_back(static_cast<std::uint8_t>(pixel & 0xFFU));
      picture.push_back(static_cast<std::uint8_t>(pixel >> 8U));
    }
  }
  return picture;
}

}  // namespace

int main() {
#ifdef _WIN32
  // Otherwise Windows changes some bytes of the messages and of the pictures.
  _setmode(_fileno(stdin), _O_BINARY);
  _setmode(_fileno(stdout), _O_BINARY);
#endif
  head_core::Receiver receiver;
  head_core::FaceGuard guard;
  for (int byte = std::getchar(); byte != EOF; byte = std::getchar()) {
    if (const auto message = receiver.receive(static_cast<std::uint8_t>(byte))) {
      const std::uint32_t now = milliseconds();
      guard.receive(message->face, now);
      const auto picture = draw(guard.step(now));
      if (std::fwrite(picture.data(), 1, picture.size(), stdout) != picture.size() ||
          std::fflush(stdout) != 0) {
        return 1;  // The simulator has stopped.
      }
    }
  }
  return 0;
}
