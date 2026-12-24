#include "head_core/face_guard.hpp"

#include <gtest/gtest.h>

#include <cmath>
#include <cstdint>
#include <limits>
#include <random>
#include <vector>

namespace head_core {
namespace {

constexpr std::uint32_t kStep = 20;  // milliseconds

TEST(FaceGuard, StartsInTheSafeState) {
  FaceGuard guard;
  const Face face = guard.step(0);
  EXPECT_TRUE(guard.link_lost());
  EXPECT_FALSE(guard.ears_powered());
  EXPECT_TRUE(face.recording_indicator);
}

TEST(FaceGuard, GoesBackToTheSafeStateWithoutMessages) {
  FaceGuard guard;
  guard.receive({.eye_yaw = 20.0F, .recording_indicator = false}, 1000);
  EXPECT_FLOAT_EQ(guard.step(1000 + kLinkTimeout).eye_yaw, 20.0F);
  EXPECT_TRUE(guard.ears_powered());
  const Face face = guard.step(1001 + kLinkTimeout);
  EXPECT_FALSE(guard.ears_powered());
  EXPECT_FLOAT_EQ(face.eye_yaw, 0.0F);
  EXPECT_TRUE(face.recording_indicator);
}

TEST(FaceGuard, WorksWhenTheClockStartsAgainFromZero) {
  constexpr std::uint32_t kEnd = std::numeric_limits<std::uint32_t>::max();
  FaceGuard guard;
  guard.receive({}, kEnd - 10);
  guard.step(kEnd - 5);
  guard.step(100);
  EXPECT_FALSE(guard.link_lost());
  guard.step(1000);
  EXPECT_TRUE(guard.link_lost());
}

TEST(FaceGuard, KeepsTheLimitsWhateverItReceives) {
  FaceGuard guard;
  float last_ear = 0.0F;
  for (std::uint32_t now = 0; now < 4000; now += kStep) {
    const float side = (now / 500) % 2 == 0 ? 327.0F : -327.0F;
    guard.receive({.eye_yaw = side, .eye_pitch = side, .ear_left = side, .ear_right = side}, now);
    const Face face = guard.step(now);
    EXPECT_LE(std::abs(face.eye_yaw), kEyeYawLimit);
    EXPECT_LE(std::abs(face.eye_pitch), kEyePitchLimit);
    EXPECT_LE(std::abs(face.ear_left), kEarLimit);
    EXPECT_LE(std::abs(face.ear_right), kEarLimit);
    EXPECT_LE(std::abs(face.ear_left - last_ear), kEarMaxSpeed * 0.0201F);
    last_ear = face.ear_left;
  }
}

TEST(FaceGuard, NeverFlashesMoreThanThreeTimesPerSecond) {
  std::mt19937 generator(1);  // NOLINT(cert-msc32-c,cert-msc51-cpp): same run every time
  std::uniform_real_distribution<float> lids(0.0F, 1.0F);
  FaceGuard guard;
  std::vector<std::uint32_t> closings;
  bool was_closed = false;
  for (std::uint32_t now = 0; now < 60000; now += kStep) {
    guard.receive({.upper_lid = lids(generator)}, now);
    const bool closed = guard.step(now).upper_lid < kClosedLid;
    if (closed && !was_closed) {
      closings.push_back(now);
    }
    was_closed = closed;
  }
  ASSERT_GT(closings.size(), 10U);
  for (std::size_t index = 3; index < closings.size(); ++index) {
    EXPECT_GT(closings[index] - closings[index - 3], 1000U);
  }
}

TEST(FaceGuard, LetsTheEyesStayClosed) {
  FaceGuard guard;
  for (std::uint32_t now = 0; now < 2000; now += kStep) {
    guard.receive({.upper_lid = 0.0F}, now);
    EXPECT_FLOAT_EQ(guard.step(now).upper_lid, 0.0F);
  }
}

}  // namespace
}  // namespace head_core
