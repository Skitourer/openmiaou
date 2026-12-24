/// Messages between the Raspberry Pi and the head board, described in docs/head-protocol.md.
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <optional>
#include <span>

#include "head_core/face.hpp"

namespace head_core {

/// Longest message once encoded, delimiter included.
inline constexpr std::size_t kMaxFrame = 24;

struct FaceMessage {
  std::uint8_t sequence = 0;
  Face face;
};

struct Status {
  std::uint8_t last_sequence = 0;
  bool touched = false;
  bool link_lost = true;
  std::uint16_t rejected_frames = 0;
};

struct EncodedFrame {
  std::array<std::uint8_t, kMaxFrame> bytes{};
  std::size_t size = 0;

  [[nodiscard]] std::span<const std::uint8_t> view() const { return {bytes.data(), size}; }
};

/// CRC-16/CCITT-FALSE.
std::uint16_t crc16(std::span<const std::uint8_t> data);

EncodedFrame encode_status(const Status& status);

/// Finds the face messages in the bytes received, whatever noise surrounds them.
class Receiver {
 public:
  /// Take one byte into account and return a message when it completes a valid one.
  std::optional<FaceMessage> receive(std::uint8_t byte);

  [[nodiscard]] std::uint16_t rejected_frames() const { return rejected_frames_; }

 private:
  std::array<std::uint8_t, kMaxFrame> buffer_{};
  std::size_t size_ = 0;
  bool too_long_ = false;
  std::uint16_t rejected_frames_ = 0;
};

}  // namespace head_core
