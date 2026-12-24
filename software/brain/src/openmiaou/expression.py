"""Eyelids, pupils and ears for each emotion."""

import random
from dataclasses import dataclass
from typing import Final

from openmiaou.emotion import Emotion
from openmiaou.limits import EAR_LIMIT, EAR_MAX_SPEED, MIN_BLINK_INTERVAL, approach, clamp


@dataclass(frozen=True)
class Expression:
    """Face to show. Openings go from 0 (closed) to 1 (wide open)."""

    upper_lid: float
    lower_lid: float
    pupil: float
    ear_left: float
    ear_right: float


# Ears: 0 faces forward, positive turns outwards.
FACES: Final = {
    Emotion.CALM: Expression(0.85, 1.0, 0.45, 5, 5),
    Emotion.HAPPY: Expression(0.75, 0.62, 0.6, 8, 8),
    Emotion.CURIOUS: Expression(1.0, 1.0, 0.7, -10, -10),
    Emotion.SURPRISED: Expression(1.0, 1.0, 1.0, -20, -20),
    Emotion.SCARED: Expression(0.7, 0.9, 0.95, 30, 30),
    Emotion.DROWSY: Expression(0.4, 0.9, 0.3, 18, 18),
    Emotion.ASLEEP: Expression(0.0, 1.0, 0.3, 22, 22),
}
LID_SPEED: Final = 6.0  # full travels per second
PUPIL_SPEED: Final = 2.5


class Face:
    """Move smoothly from one expression to the next."""

    def __init__(self) -> None:
        self.current = FACES[Emotion.CALM]

    def step(self, emotion: Emotion, seconds: float) -> Expression:
        """Advance the face towards an emotion."""
        now, goal = self.current, FACES[emotion]
        lid, ear = LID_SPEED * seconds, EAR_MAX_SPEED * seconds
        self.current = Expression(
            upper_lid=approach(now.upper_lid, goal.upper_lid, lid),
            lower_lid=approach(now.lower_lid, goal.lower_lid, lid),
            pupil=approach(now.pupil, goal.pupil, PUPIL_SPEED * seconds),
            ear_left=clamp(approach(now.ear_left, goal.ear_left, ear), -EAR_LIMIT, EAR_LIMIT),
            ear_right=clamp(approach(now.ear_right, goal.ear_right, ear), -EAR_LIMIT, EAR_LIMIT),
        )
        return self.current


class Blinker:
    """Close the eyes from time to time, slowly when the robot is happy, as cats do."""

    QUICK: Final = 0.2  # seconds
    SLOW: Final = 1.0  # seconds

    def __init__(self, generator: random.Random) -> None:
        self._generator = generator
        self._wait = 2.0
        self._elapsed = 0.0
        self._duration = 0.0

    def step(self, emotion: Emotion, seconds: float) -> float:
        """Advance the blink and return the opening left, from 0 to 1."""
        if self._duration > 0:
            self._elapsed += seconds
            if self._elapsed < self._duration:
                return abs(2 * self._elapsed / self._duration - 1)
            self._duration = 0.0
        self._wait -= seconds
        if self._wait <= 0 and emotion not in (Emotion.SURPRISED, Emotion.ASLEEP):
            self._elapsed = 0.0
            self._duration = self.SLOW if emotion is Emotion.HAPPY else self.QUICK
            self._wait = max(MIN_BLINK_INTERVAL, self._generator.uniform(1.5, 6.0))
        return 1.0
