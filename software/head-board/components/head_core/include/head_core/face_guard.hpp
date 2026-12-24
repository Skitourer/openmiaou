/// Last barrier before the screens and the ears: it holds even if the Raspberry Pi misbehaves.
#pragma once

#include <cstdint>
#include <optional>

#include "head_core/face.hpp"

namespace head_core {

/// Same limit as software/brain/src/openmiaou/limits.py, for the same reason.
inline constexpr float kEarLimit = 30.0F;       // degrees
inline constexpr float kEarMaxSpeed = 240.0F;   // degrees per second
inline constexpr float kEyeYawLimit = 25.0F;    // degrees
inline constexpr float kEyePitchLimit = 18.0F;  // degrees

/// Without a valid message for this long, the head goes to its safe state (requirement E8).
inline constexpr std::uint32_t kLinkTimeout = 500;  // milliseconds

/// Requirement S2: never more than 3 flashes per second. An eye that closes counts as one.
inline constexpr std::uint32_t kMinClosingInterval = 334;  // milliseconds
inline constexpr float kClosedLid = 0.2F;

class FaceGuard {
 public:
  /// Take a new face from the Raspberry Pi into account.
  void receive(const Face& face, std::uint32_t now);

  /// Return the face to show. Call it at a regular pace.
  const Face& step(std::uint32_t now);

  [[nodiscard]] bool link_lost() const { return link_lost_; }

  /// The ears are only driven while the Raspberry Pi answers, so that they yield to a hand.
  [[nodiscard]] bool ears_powered() const { return !link_lost_; }

 private:
  float guard_upper_lid(float wanted, std::uint32_t now);

  Face wanted_;
  Face shown_;
  std::uint32_t received_at_ = 0;
  std::uint32_t stepped_at_ = 0;
  std::optional<std::uint32_t> closed_at_;
  bool closed_ = false;
  bool link_lost_ = true;
};

}  // namespace head_core
