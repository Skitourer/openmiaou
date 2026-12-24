#include "head_core/eye.hpp"

#include <gtest/gtest.h>

#include <array>

namespace head_core {
namespace {

constexpr std::uint16_t kDark = 0x10C3;
constexpr std::uint16_t kIris = 0x3594;
constexpr std::uint16_t kLid = 0xC637;
constexpr std::uint16_t kIndicator = 0xFCE3;

std::uint16_t pixel(const Face& face, int x, int y) {
  std::array<std::uint16_t, kEyeSize> line{};
  draw_eye_line(face, y, line);
  return line.at(static_cast<std::size_t>(x));
}

TEST(Eye, ShowsThePupilInTheIris) {
  const Face face{.pupil = 0.5F, .recording_indicator = false};
  EXPECT_EQ(pixel(face, 120, 120), kDark);
  EXPECT_EQ(pixel(face, 40, 120), kIris);
  EXPECT_EQ(pixel(face, 5, 120), kDark);
}

TEST(Eye, WidensThePupil) {
  EXPECT_EQ(pixel({.pupil = 0.0F}, 80, 120), kIris);
  EXPECT_EQ(pixel({.pupil = 1.0F}, 80, 120), kDark);
}

TEST(Eye, LooksToTheRobotsLeftOnTheRightOfThePicture) {
  EXPECT_EQ(pixel({.eye_yaw = 25.0F}, 235, 120), kIris);
  EXPECT_EQ(pixel({.eye_yaw = -25.0F}, 235, 120), kDark);
}

TEST(Eye, HidesEverythingWhenClosed) {
  const Face face{.upper_lid = 0.0F, .recording_indicator = false};
  EXPECT_EQ(pixel(face, 120, 60), kLid);
  EXPECT_EQ(pixel(face, 10, 120), kLid);
}

TEST(Eye, ShowsTheIndicatorEvenWhenClosed) {
  constexpr int kHeight = 23;
  for (const float opening : {0.0F, 0.5F, 1.0F}) {
    EXPECT_EQ(pixel({.upper_lid = opening, .recording_indicator = true}, 120, kHeight), kIndicator);
    EXPECT_NE(pixel({.upper_lid = opening, .recording_indicator = false}, 120, kHeight),
              kIndicator);
  }
}

TEST(Eye, DrawsEveryFaceWithoutLeavingTheLine) {
  // The sanitizers stop the test if a pixel outside the line is touched.
  std::array<std::uint16_t, kEyeSize> line{};
  for (const float angle : {-90.0F, 0.0F, 90.0F}) {
    for (const float ratio : {0.0F, 0.3F, 1.0F}) {
      const Face face{.eye_yaw = angle,
                      .eye_pitch = angle,
                      .upper_lid = ratio,
                      .lower_lid = ratio,
                      .pupil = ratio};
      for (int y = 0; y < kEyeSize; ++y) {
        draw_eye_line(face, y, line);
      }
    }
  }
}

}  // namespace
}  // namespace head_core
