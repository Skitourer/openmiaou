#include "head_core/touch.hpp"

#include <gtest/gtest.h>

namespace head_core {
namespace {

constexpr std::uint32_t kUntouched = 30000;
constexpr std::uint32_t kTouched = 32000;

TEST(TouchDetector, NeedsSeveralReadingsInARow) {
  TouchDetector detector;
  EXPECT_FALSE(detector.update(kTouched, kUntouched));
  EXPECT_FALSE(detector.update(kTouched, kUntouched));
  EXPECT_FALSE(detector.update(kUntouched, kUntouched));
  EXPECT_FALSE(detector.update(kTouched, kUntouched));
  EXPECT_FALSE(detector.update(kTouched, kUntouched));
  EXPECT_TRUE(detector.update(kTouched, kUntouched));
}

TEST(TouchDetector, DoesNotFlickerNearTheThreshold) {
  TouchDetector detector;
  for (int index = 0; index < 3; ++index) {
    detector.update(kTouched, kUntouched);
  }
  for (int index = 0; index < 10; ++index) {
    EXPECT_TRUE(detector.update(kUntouched + 600, kUntouched));
  }
  for (int index = 0; index < 3; ++index) {
    detector.update(kUntouched + 300, kUntouched);
  }
  EXPECT_FALSE(detector.update(kUntouched, kUntouched));
}

TEST(TouchDetector, IgnoresReadingsBeforeTheFirstMeasure) {
  TouchDetector detector;
  for (int index = 0; index < 5; ++index) {
    EXPECT_FALSE(detector.update(kTouched, 0));
  }
}

}  // namespace
}  // namespace head_core
