#include "head_core/face_guard.hpp"

#include <algorithm>

namespace head_core {
namespace {

/// Calm face looking ahead. The recording indicator is on, because the head no longer knows
/// whether the camera and the microphone work: it must not claim that they are off.
constexpr Face kSafeFace{.eye_yaw = 0.0F,
                         .eye_pitch = 0.0F,
                         .upper_lid = 0.5F,
                         .lower_lid = 1.0F,
                         .pupil = 0.4F,
                         .ear_left = 0.0F,
                         .ear_right = 0.0F,
                         .recording_indicator = true};

/// A longer pause between two steps never makes the ears jump.
constexpr std::uint32_t kMaxStep = 100;  // milliseconds

float approach(float value, float target, float max_change) {
  return value + std::clamp(target - value, -max_change, max_change);
}

}  // namespace

void FaceGuard::receive(const Face& face, std::uint32_t now) {
  wanted_ = {.eye_yaw = std::clamp(face.eye_yaw, -kEyeYawLimit, kEyeYawLimit),
             .eye_pitch = std::clamp(face.eye_pitch, -kEyePitchLimit, kEyePitchLimit),
             .upper_lid = std::clamp(face.upper_lid, 0.0F, 1.0F),
             .lower_lid = std::clamp(face.lower_lid, 0.0F, 1.0F),
             .pupil = std::clamp(face.pupil, 0.0F, 1.0F),
             .ear_left = std::clamp(face.ear_left, -kEarLimit, kEarLimit),
             .ear_right = std::clamp(face.ear_right, -kEarLimit, kEarLimit),
             .recording_indicator = face.recording_indicator};
  received_at_ = now;
  link_lost_ = false;
}

const Face& FaceGuard::step(std::uint32_t now) {
  // Unsigned differences stay right when the millisecond counter starts again from 0.
  const std::uint32_t elapsed = std::min(now - stepped_at_, kMaxStep);
  stepped_at_ = now;
  if (!link_lost_ && now - received_at_ > kLinkTimeout) {
    link_lost_ = true;
  }
  const Face& target = link_lost_ ? kSafeFace : wanted_;
  const float ear_change = kEarMaxSpeed * static_cast<float>(elapsed) / 1000.0F;
  const float ear_left = approach(shown_.ear_left, target.ear_left, ear_change);
  const float ear_right = approach(shown_.ear_right, target.ear_right, ear_change);
  shown_ = target;
  shown_.ear_left = ear_left;
  shown_.ear_right = ear_right;
  shown_.upper_lid = guard_upper_lid(target.upper_lid, now);
  return shown_;
}

float FaceGuard::guard_upper_lid(float wanted, std::uint32_t now) {
  const bool closing = wanted < kClosedLid;
  if (closing && !closed_) {
    if (closed_at_ && now - *closed_at_ < kMinClosingInterval) {
      return kClosedLid;
    }
    closed_at_ = now;
  }
  closed_ = closing;
  return wanted;
}

}  // namespace head_core
