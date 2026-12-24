"""Hard limits of the head. Behaviour code may stay below them, never above."""

from typing import Final

# Joint limits of hardware/mechanical/head-stand/source/main.asm.txt.
# Yaw is positive towards the robot's left, pitch is positive upwards.
NECK_YAW_LIMIT: Final = 70.0
NECK_PITCH_MIN: Final = -15.0
NECK_PITCH_MAX: Final = 40.0

# The 3D model allows 30 degrees one way and 80 the other. Only the common part is used until
# the direction is checked on the real ears.
EAR_LIMIT: Final = 30.0

# Project choices, far below what the servos can do, so that a hand meets a slow head.
NECK_MAX_SPEED: Final = 60.0  # degrees per second
NECK_MAX_ACCELERATION: Final = 240.0  # degrees per second squared
EAR_MAX_SPEED: Final = 240.0  # degrees per second

# Travel of the drawn iris, in degrees of apparent gaze. Project choice.
EYE_YAW_LIMIT: Final = 25.0
EYE_PITCH_LIMIT: Final = 18.0

# docs/safety-requirements.md, S2: never more than 3 flashes per second. A blink is counted as
# a flash because it turns a whole screen dark, and starts at least this many seconds apart.
MIN_BLINK_INTERVAL: Final = 0.4

# Highest sample of any sound, from 0 to 1. It leaves headroom, but does not prove the 80 dB(A)
# of requirement S1: the level must be measured on the real loudspeaker.
MAX_SOUND_LEVEL: Final = 0.5


def clamp(value: float, low: float, high: float) -> float:
    """Return the value brought back between two bounds."""
    return max(low, min(high, value))


def approach(value: float, target: float, max_change: float) -> float:
    """Return the value moved towards a target by at most a given change."""
    return value + clamp(target - value, -max_change, max_change)
