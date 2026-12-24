/// What the head shows at one instant.
#pragma once

namespace head_core {

/// Angles are in degrees. Openings and the pupil go from 0 to 1.
struct Face {
  float eye_yaw = 0.0F;    ///< Positive towards the robot's left.
  float eye_pitch = 0.0F;  ///< Positive upwards.
  float upper_lid = 1.0F;
  float lower_lid = 1.0F;
  float pupil = 0.5F;
  float ear_left = 0.0F;  ///< Positive outwards.
  float ear_right = 0.0F;
  /// Requirement D5: the camera or the microphone may be working.
  bool recording_indicator = true;

  bool operator==(const Face&) const = default;
};

}  // namespace head_core
