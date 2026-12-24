"""Where the robot looks: the eyes jump first, then the neck follows."""

import math
import random
from dataclasses import dataclass
from typing import Final

from openmiaou.emotion import Emotion
from openmiaou.limits import (
    EYE_PITCH_LIMIT,
    EYE_YAW_LIMIT,
    NECK_MAX_ACCELERATION,
    NECK_MAX_SPEED,
    NECK_PITCH_MAX,
    NECK_PITCH_MIN,
    NECK_YAW_LIMIT,
    approach,
    clamp,
)
from openmiaou.perception import Direction

EYE_SPEED: Final = 300.0  # degrees per second, close to a quick glance
NECK_START: Final = 10.0  # degrees of eye offset before the neck moves
NECK_STOP: Final = 1.0
ASLEEP_POSE: Final = Direction(0.0, -12.0)


@dataclass(frozen=True)
class Gaze:
    """Neck angles from the body and eye angles from the head, in degrees."""

    neck: Direction
    eyes: Direction


class NeckAxis:
    """One neck joint with limited range, speed and acceleration."""

    def __init__(self, low: float, high: float) -> None:
        self._low = low
        self._high = high
        self._speed = 0.0
        self._moving = False
        self.angle = 0.0

    def step(self, target: float, seconds: float) -> float:
        """Advance the joint towards a target, once it is far enough to be worth moving."""
        gap = clamp(target, self._low, self._high) - self.angle
        if abs(gap) > NECK_START:
            self._moving = True
        elif abs(gap) < NECK_STOP:
            self._moving = False
        wanted = 0.0
        if self._moving:
            # Fastest speed from which the joint can still stop in time, taken with a margin.
            braking = math.sqrt(NECK_MAX_ACCELERATION * abs(gap))
            wanted = math.copysign(min(NECK_MAX_SPEED, braking), gap)
        self._speed = approach(self._speed, wanted, NECK_MAX_ACCELERATION * seconds)
        self.angle = clamp(self.angle + self._speed * seconds, self._low, self._high)
        return self.angle


class GazeController:
    """Follow a person, or look around when there is nobody."""

    def __init__(self, generator: random.Random) -> None:
        self._generator = generator
        self._yaw = NeckAxis(-NECK_YAW_LIMIT, NECK_YAW_LIMIT)
        self._pitch = NeckAxis(NECK_PITCH_MIN, NECK_PITCH_MAX)
        self._eyes = Direction(0.0, 0.0)
        self._wander = Direction(0.0, 0.0)
        self._wander_left = 0.0

    def step(self, person: Direction | None, emotion: Emotion, seconds: float) -> Gaze:
        """Advance the eyes and the neck."""
        target = self._target(person, emotion, seconds)
        neck = Direction(
            self._yaw.step(target.yaw, seconds), self._pitch.step(target.pitch, seconds)
        )
        change = EYE_SPEED * seconds
        self._eyes = Direction(
            _eye_step(self._eyes.yaw, target.yaw - neck.yaw, change, EYE_YAW_LIMIT),
            _eye_step(self._eyes.pitch, target.pitch - neck.pitch, change, EYE_PITCH_LIMIT),
        )
        return Gaze(neck, self._eyes)

    def _target(self, person: Direction | None, emotion: Emotion, seconds: float) -> Direction:
        if emotion is Emotion.ASLEEP:
            return ASLEEP_POSE
        if person is not None:
            return person
        self._wander_left -= seconds
        if self._wander_left <= 0:
            drowsy = emotion is Emotion.DROWSY
            spread = 10.0 if drowsy else 40.0
            self._wander = Direction(
                self._generator.uniform(-spread, spread),
                -8.0 if drowsy else self._generator.uniform(-8.0, 20.0),
            )
            self._wander_left = self._generator.uniform(2.0, 5.0)
        return self._wander


def _eye_step(angle: float, target: float, change: float, limit: float) -> float:
    return clamp(approach(angle, target, change), -limit, limit)
