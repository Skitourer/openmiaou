/// Decides whether someone pets the head from the readings of the touch pad.
#pragma once

#include <cstdint>

namespace head_core {

/// Rise above the untouched reading that counts as a touch, then as its end. To be set on the
/// real head: test D7 of docs/board-tests.md asks for 48 strokes detected out of 50.
inline constexpr float kTouchStart = 0.03F;
inline constexpr float kTouchEnd = 0.015F;

/// Readings in a row needed to change state, so that one disturbed reading does nothing.
inline constexpr std::uint8_t kReadingsToChange = 3;

class TouchDetector {
 public:
  /// Take a reading and the untouched level measured by the chip, and return the state.
  bool update(std::uint32_t reading, std::uint32_t untouched);

 private:
  bool touched_ = false;
  std::uint8_t opposite_readings_ = 0;
};

}  // namespace head_core
