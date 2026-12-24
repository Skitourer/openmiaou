#include "head_core/protocol.hpp"

#include <gtest/gtest.h>

#include <algorithm>
#include <array>
#include <cstdint>
#include <optional>
#include <random>
#include <span>
#include <string_view>
#include <vector>

namespace head_core {
namespace {

// Same message as in software/brain/tests/test_head_link.py: both sides must agree on it.
constexpr std::array<std::uint8_t, 18> kExample{0x08, 0x01, 0x07, 0xC4, 0x09, 0xF8,
                                                0xF8, 0xFF, 0x09, 0x80, 0xE6, 0xFB,
                                                0xB8, 0x0B, 0x01, 0xA8, 0xF8, 0x00};

std::optional<FaceMessage> feed(Receiver& receiver, std::span<const std::uint8_t> bytes) {
  std::optional<FaceMessage> last;
  for (const std::uint8_t byte : bytes) {
    if (const auto message = receiver.receive(byte)) {
      last = message;
    }
  }
  return last;
}

TEST(Crc16, MatchesThePublishedCheckValue) {
  constexpr std::string_view kText = "123456789";
  const std::vector<std::uint8_t> data(kText.begin(), kText.end());
  EXPECT_EQ(crc16(data), 0x29B1);
}

TEST(Receiver, ReadsTheExampleMessage) {
  Receiver receiver;
  const auto message = feed(receiver, kExample);
  if (!message.has_value()) {
    FAIL() << "the message was refused";
  }
  EXPECT_EQ(message->sequence, 7);
  const Face& face = message->face;
  EXPECT_FLOAT_EQ(face.eye_yaw, 25.0F);
  EXPECT_FLOAT_EQ(face.eye_pitch, -18.0F);
  EXPECT_FLOAT_EQ(face.upper_lid, 1.0F);
  EXPECT_FLOAT_EQ(face.lower_lid, 0.0F);
  EXPECT_NEAR(face.pupil, 0.5F, 0.01F);
  EXPECT_FLOAT_EQ(face.ear_left, -10.5F);
  EXPECT_FLOAT_EQ(face.ear_right, 30.0F);
  EXPECT_TRUE(face.recording_indicator);
  EXPECT_EQ(receiver.rejected_frames(), 0);
}

TEST(Receiver, RefusesEveryMessageWithOneWrongBit) {
  for (std::size_t bit = 0; bit < (kExample.size() - 1) * 8; ++bit) {
    auto damaged = kExample;
    damaged.at(bit / 8) = static_cast<std::uint8_t>(damaged.at(bit / 8) ^ (1U << (bit % 8)));
    Receiver receiver;
    EXPECT_FALSE(feed(receiver, damaged).has_value()) << "bit " << bit;
    EXPECT_GE(receiver.rejected_frames(), 1);
  }
}

TEST(Receiver, FindsMessagesAgainAfterNoise) {
  std::mt19937 generator(1);  // NOLINT(cert-msc32-c,cert-msc51-cpp): same noise at every run
  std::uniform_int_distribution<int> bytes(0, 255);
  Receiver receiver;
  for (int round = 0; round < 2000; ++round) {
    for (int index = 0; index < 40; ++index) {
      EXPECT_FALSE(receiver.receive(static_cast<std::uint8_t>(bytes(generator))).has_value());
    }
    receiver.receive(0);
    ASSERT_TRUE(feed(receiver, kExample).has_value());
  }
}

TEST(Status, IsEncodedAsTheRaspberryPiExpects) {
  const EncodedFrame frame = encode_status(
      {.last_sequence = 0, .touched = true, .link_lost = false, .rejected_frames = 258});
  const auto bytes = frame.view();
  // Same message as in software/brain/tests/test_head_link.py.
  constexpr std::array<std::uint8_t, 9> kExpected{0x02, 0x81, 0x06, 0x01, 0x02,
                                                  0x01, 0xFE, 0xD8, 0x00};
  EXPECT_TRUE(std::ranges::equal(bytes, kExpected));
}

}  // namespace
}  // namespace head_core
