#include "head_core/touch.hpp"

namespace head_core {

bool TouchDetector::update(std::uint32_t reading, std::uint32_t untouched) {
  if (untouched == 0) {
    return touched_;  // The chip has not measured anything yet.
  }
  const float rise = static_cast<float>(reading) / static_cast<float>(untouched) - 1.0F;
  const bool now_touched = rise > (touched_ ? kTouchEnd : kTouchStart);
  if (now_touched == touched_) {
    opposite_readings_ = 0;
  } else if (++opposite_readings_ >= kReadingsToChange) {
    touched_ = now_touched;
    opposite_readings_ = 0;
  }
  return touched_;
}

}  // namespace head_core
