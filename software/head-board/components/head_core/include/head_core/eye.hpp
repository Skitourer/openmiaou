/// Drawing of one eye on a round screen, line by line, so that no full picture is stored.
#pragma once

#include <cstdint>
#include <span>

#include "head_core/face.hpp"

namespace head_core {

inline constexpr int kEyeSize = 240;  // pixels, width and height of the GC9A01 screen

/// Draw one line of kEyeSize pixels in RGB565. Both eyes show the same picture.
void draw_eye_line(const Face& face, int line, std::span<std::uint16_t, kEyeSize> pixels);

}  // namespace head_core
