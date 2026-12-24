/// Two small servos that turn the ears.
#pragma once

namespace ears {

void start();

/// Turn the ears. Angles in degrees, positive outwards.
void turn(float left, float right);

/// Stop driving the servos, so that the ears yield to a hand.
void release();

}  // namespace ears
