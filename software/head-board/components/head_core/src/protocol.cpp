#include "head_core/protocol.hpp"

#include <limits>

namespace head_core {
namespace {

constexpr std::uint8_t kFaceType = 0x01;
constexpr std::uint8_t kStatusType = 0x81;
constexpr std::size_t kFaceSize = 14;
constexpr std::size_t kStatusSize = 5;
constexpr std::size_t kCrcSize = 2;

/// Replace the message by its decoded form and return its size, or nothing if it is malformed.
/// Consistent Overhead Byte Stuffing: each block starts with the distance to the next zero.
std::optional<std::size_t> decode_cobs(std::span<std::uint8_t> data) {
  std::size_t read = 0;
  std::size_t written = 0;
  while (read < data.size()) {
    const std::size_t block = data[read];
    if (block == 0 || read + block > data.size()) {
      return std::nullopt;
    }
    for (std::size_t offset = 1; offset < block; ++offset) {
      data[written++] = data[read + offset];
    }
    read += block;
    if (read < data.size()) {
      data[written++] = 0;
    }
  }
  return written;
}

EncodedFrame encode_cobs(std::span<const std::uint8_t> data) {
  EncodedFrame frame;
  std::size_t block_start = 0;
  std::size_t written = 1;
  for (const std::uint8_t byte : data) {
    if (byte == 0) {
      frame.bytes.at(block_start) = static_cast<std::uint8_t>(written - block_start);
      block_start = written++;
    } else {
      frame.bytes.at(written++) = byte;
    }
  }
  frame.bytes.at(block_start) = static_cast<std::uint8_t>(written - block_start);
  frame.bytes.at(written++) = 0;
  frame.size = written;
  return frame;
}

float read_angle(std::span<const std::uint8_t> data, std::size_t index) {
  const auto raw = static_cast<std::uint16_t>(data[index] | (data[index + 1] << 8U));
  return static_cast<float>(static_cast<std::int16_t>(raw)) / 100.0F;
}

float read_ratio(std::uint8_t value) { return static_cast<float>(value) / 255.0F; }

FaceMessage read_face(std::span<const std::uint8_t> data) {
  return {.sequence = data[1],
          .face = {.eye_yaw = read_angle(data, 2),
                   .eye_pitch = read_angle(data, 4),
                   .upper_lid = read_ratio(data[6]),
                   .lower_lid = read_ratio(data[7]),
                   .pupil = read_ratio(data[8]),
                   .ear_left = read_angle(data, 9),
                   .ear_right = read_angle(data, 11),
                   .recording_indicator = (data[13] & 1U) != 0}};
}

}  // namespace

std::uint16_t crc16(std::span<const std::uint8_t> data) {
  std::uint16_t crc = 0xFFFF;
  for (const std::uint8_t byte : data) {
    crc = static_cast<std::uint16_t>(crc ^ (byte << 8U));
    for (int bit = 0; bit < 8; ++bit) {
      const bool carry = (crc & 0x8000U) != 0;
      crc = static_cast<std::uint16_t>((crc << 1U) ^ (carry ? 0x1021U : 0U));
    }
  }
  return crc;
}

EncodedFrame encode_status(const Status& status) {
  std::array<std::uint8_t, kStatusSize + kCrcSize> data{};
  data[0] = kStatusType;
  data[1] = status.last_sequence;
  data[2] = static_cast<std::uint8_t>((status.touched ? 1U : 0U) | (status.link_lost ? 2U : 0U));
  data[3] = static_cast<std::uint8_t>(status.rejected_frames & 0xFFU);
  data[4] = static_cast<std::uint8_t>(status.rejected_frames >> 8U);
  const std::uint16_t crc = crc16(std::span(data).first<kStatusSize>());
  data[5] = static_cast<std::uint8_t>(crc & 0xFFU);
  data[6] = static_cast<std::uint8_t>(crc >> 8U);
  return encode_cobs(data);
}

std::optional<FaceMessage> Receiver::receive(std::uint8_t byte) {
  if (byte != 0) {
    if (size_ < buffer_.size()) {
      buffer_.at(size_++) = byte;
    } else {
      too_long_ = true;
    }
    return std::nullopt;
  }
  const std::span<std::uint8_t> frame = std::span(buffer_).first(size_);
  const bool complete = !too_long_;
  size_ = 0;
  too_long_ = false;
  if (frame.empty()) {
    return std::nullopt;  // Two delimiters in a row are allowed.
  }
  const auto decoded = complete ? decode_cobs(frame) : std::nullopt;
  if (decoded == kFaceSize + kCrcSize && frame[0] == kFaceType) {
    const auto received = static_cast<std::uint16_t>(frame[14] | (frame[15] << 8U));
    if (received == crc16(frame.first(kFaceSize))) {
      return read_face(frame);
    }
  }
  // Stops at the highest value: starting again from 0 would hide a bad cable.
  if (rejected_frames_ < std::numeric_limits<std::uint16_t>::max()) {
    ++rejected_frames_;
  }
  return std::nullopt;
}

}  // namespace head_core
