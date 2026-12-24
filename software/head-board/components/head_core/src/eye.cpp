#include "head_core/eye.hpp"

#include <algorithm>
#include <cmath>

namespace head_core {
namespace {

using Line = std::span<std::uint16_t, kEyeSize>;

struct Color {
  float red;
  float green;
  float blue;
};

/// Shapes and colours of the simulator page (drawing.js), enlarged from its 58 pixel eyes.
constexpr float kRadius = static_cast<float>(kEyeSize) / 2.0F;
constexpr float kScale = kRadius / 58.0F;
constexpr Color kDark{20, 23, 28};
constexpr Color kIris{47, 179, 168};
constexpr Color kWhite{255, 255, 255};
constexpr Color kLid{201, 198, 189};
constexpr Color kLash{75, 79, 90};
constexpr Color kIndicator{255, 159, 28};

constexpr std::uint32_t scale_channel(float channel, float highest) {
  // NOLINTNEXTLINE(bugprone-incorrect-roundings): never negative, and lround is not constexpr
  return static_cast<std::uint32_t>(channel * highest / 255.0F + 0.5F);
}

constexpr std::uint16_t to_rgb565(const Color& color) {
  const std::uint32_t red = scale_channel(color.red, 31.0F);
  const std::uint32_t green = scale_channel(color.green, 63.0F);
  const std::uint32_t blue = scale_channel(color.blue, 31.0F);
  return static_cast<std::uint16_t>((red << 11U) | (green << 5U) | blue);
}

Color to_color(std::uint16_t pixel) {
  return {.red = static_cast<float>(pixel >> 11U) * 255.0F / 31.0F,
          .green = static_cast<float>((pixel >> 5U) & 0x3FU) * 255.0F / 63.0F,
          .blue = static_cast<float>(pixel & 0x1FU) * 255.0F / 31.0F};
}

void blend(std::uint16_t& pixel, const Color& color, float amount) {
  const Color under = to_color(pixel);
  pixel = to_rgb565({.red = under.red + (color.red - under.red) * amount,
                     .green = under.green + (color.green - under.green) * amount,
                     .blue = under.blue + (color.blue - under.blue) * amount});
}

/// Fill from one position to another, measured from the centre. Partly covered pixels are
/// blended, which softens the edges.
void fill(Line pixels, float from, float to, const Color& color) {
  const float left = std::clamp(from + kRadius, 0.0F, static_cast<float>(kEyeSize));
  const float right = std::clamp(to + kRadius, 0.0F, static_cast<float>(kEyeSize));
  if (right <= left) {
    return;
  }
  const int first = static_cast<int>(left);
  const int last = std::min(static_cast<int>(right), kEyeSize - 1);
  const std::uint16_t plain = to_rgb565(color);
  for (int x = first; x <= last; ++x) {
    const float start = std::max(left, static_cast<float>(x));
    const float cover = std::min(right, static_cast<float>(x) + 1.0F) - start;
    if (cover >= 1.0F) {
      pixels[static_cast<std::size_t>(x)] = plain;
    } else if (cover > 0.0F) {
      blend(pixels[static_cast<std::size_t>(x)], color, cover);
    }
  }
}

struct Ellipse {
  float x;
  float y;
  float radius_x;
  float radius_y;

  /// Half width at a height, or a negative number outside the ellipse.
  [[nodiscard]] float half_width(float height) const {
    const float ratio = (height - y) / radius_y;
    const float inside = 1.0F - ratio * ratio;
    return inside <= 0.0F ? -1.0F : radius_x * std::sqrt(inside);
  }
};

void fill_ellipse(Line pixels, float height, const Ellipse& ellipse, const Color& color) {
  const float half_width = ellipse.half_width(height);
  if (half_width > 0.0F) {
    fill(pixels, ellipse.x - half_width, ellipse.x + half_width, color);
  }
}

void draw_upper_lid(Line pixels, float height, float opening) {
  const float edge = -kRadius + 2.0F * kRadius * (1.0F - opening);
  const float cover = std::clamp(edge - height + 0.5F, 0.0F, 1.0F);
  if (cover >= 1.0F) {
    std::ranges::fill(pixels, to_rgb565(kLid));
  } else if (cover > 0.0F) {
    for (std::uint16_t& pixel : pixels) {
      blend(pixel, kLid, cover);
    }
  }
}

void draw_lower_lid(Line pixels, float height, float opening) {
  const float closed = 1.0F - opening;
  if (closed <= 0.0F) {
    return;
  }
  // The edge rises in the middle, as a cheek does when smiling.
  const float middle = kRadius - 2.0F * kRadius * closed - 4.0F * kScale * closed;
  const float rise = 18.0F * kScale * closed;
  if (height + 0.5F <= middle) {
    return;
  }
  for (int x = 0; x < kEyeSize; ++x) {
    const float across = (static_cast<float>(x) + 0.5F) / kRadius - 1.0F;
    const float edge = middle + rise * across * across;
    const float cover = std::clamp(height - edge + 0.5F, 0.0F, 1.0F);
    if (cover > 0.0F) {
      blend(pixels[static_cast<std::size_t>(x)], kLid, cover);
    }
  }
}

/// Curved lash of a closed eye.
void draw_lash(Line pixels, float height) {
  constexpr float kTop = 5.9F * kScale;
  if (height < kTop) {
    return;
  }
  const Ellipse outside{
      .x = 0.0F, .y = -20.0F * kScale, .radius_x = 47.0F * kScale, .radius_y = 47.0F * kScale};
  const Ellipse inside{
      .x = 0.0F, .y = -20.0F * kScale, .radius_x = 41.0F * kScale, .radius_y = 41.0F * kScale};
  const float outer = outside.half_width(height);
  const float inner = std::max(0.0F, inside.half_width(height));
  if (outer > 0.0F) {
    fill(pixels, -outer, -inner, kLash);
    fill(pixels, inner, outer, kLash);
  }
}

}  // namespace

void draw_eye_line(const Face& face, int line, Line pixels) {
  const float height = static_cast<float>(line) + 0.5F - kRadius;
  std::ranges::fill(pixels, to_rgb565(kDark));
  const float x = face.eye_yaw * 0.9F * kScale;
  const float y = -face.eye_pitch * 0.9F * kScale;
  const float iris = 48.0F * kScale;
  fill_ellipse(pixels, height, {.x = x, .y = y, .radius_x = iris, .radius_y = iris}, kIris);
  fill_ellipse(pixels, height,
               {.x = x,
                .y = y,
                .radius_x = (8.0F + 26.0F * face.pupil) * kScale,
                .radius_y = 38.0F * kScale},
               kDark);
  fill_ellipse(pixels, height,
               {.x = x + 14.0F * kScale,
                .y = y - 18.0F * kScale,
                .radius_x = 9.0F * kScale,
                .radius_y = 9.0F * kScale},
               kWhite);
  draw_upper_lid(pixels, height, face.upper_lid);
  draw_lower_lid(pixels, height, face.lower_lid);
  if (face.upper_lid < 0.03F) {
    draw_lash(pixels, height);
  }
  // Requirement D5: drawn last, so that neither a lid nor a blink ever hides it.
  if (face.recording_indicator) {
    const Ellipse dot{
        .x = 0.0F, .y = -47.0F * kScale, .radius_x = 9.0F * kScale, .radius_y = 9.0F * kScale};
    fill_ellipse(pixels, height, dot, kDark);
    fill_ellipse(pixels, height,
                 {.x = dot.x, .y = dot.y, .radius_x = 7.0F * kScale, .radius_y = 7.0F * kScale},
                 kIndicator);
  }
}

}  // namespace head_core
