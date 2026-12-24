"""Mood of the robot and the emotion it shows."""

import math
from enum import StrEnum
from typing import Final

from openmiaou.limits import clamp
from openmiaou.perception import Perception


class Emotion(StrEnum):
    """Emotion shown by the eyes and the ears."""

    CALM = "calm"
    HAPPY = "happy"
    CURIOUS = "curious"
    SURPRISED = "surprised"
    SCARED = "scared"
    DROWSY = "drowsy"
    ASLEEP = "asleep"


# All values below are design choices, tuned by eye in the simulator.
REST_PLEASURE: Final = 0.1
REST_ENERGY: Final = 0.35
DROWSY_ENERGY: Final = 0.05
PLEASURE_DECAY: Final = 20.0  # seconds
ENERGY_DECAY: Final = 10.0  # seconds
SECONDS_BEFORE_DROWSY: Final = 45.0
SURPRISE_DURATION: Final = 1.2  # seconds
MIN_EMOTION_DURATION: Final = 0.8  # seconds, so that the face never flickers


class Mood:
    """Pleasure and energy that rise with events, then fade.

    Being left alone only makes the robot drowsy, never sad: it must not make a child feel
    guilty for walking away.
    """

    def __init__(self) -> None:
        self.pleasure = REST_PLEASURE
        self.energy = REST_ENERGY
        self.emotion = Emotion.CALM
        self._seconds_alone = 0.0
        self._surprise_left = 0.0
        self._emotion_age = MIN_EMOTION_DURATION
        self._person_was_seen = False

    def step(self, perception: Perception, seconds: float) -> Emotion:
        """Advance the mood and return the emotion to show."""
        self._fade(perception, seconds)
        self._react(perception, seconds)
        self._emotion_age += seconds
        wanted = self._wanted_emotion()
        urgent = wanted is Emotion.SURPRISED
        if wanted is not self.emotion and (urgent or self._emotion_age >= MIN_EMOTION_DURATION):
            self.emotion = wanted
            self._emotion_age = 0.0
        return self.emotion

    def _fade(self, perception: Perception, seconds: float) -> None:
        has_company = (
            perception.person is not None
            or perception.petted
            or perception.spoken_to
            or perception.loud_noise
        )
        self._seconds_alone = 0.0 if has_company else self._seconds_alone + seconds
        drowsy = self._seconds_alone >= SECONDS_BEFORE_DROWSY
        rest_energy = DROWSY_ENERGY if drowsy else REST_ENERGY
        self.pleasure += (REST_PLEASURE - self.pleasure) * -math.expm1(-seconds / PLEASURE_DECAY)
        self.energy += (rest_energy - self.energy) * -math.expm1(-seconds / ENERGY_DECAY)
        self._surprise_left = max(0.0, self._surprise_left - seconds)

    def _react(self, perception: Perception, seconds: float) -> None:
        person_is_seen = perception.person is not None
        if person_is_seen and not self._person_was_seen:
            self.pleasure += 0.25
            self.energy += 0.35
        self._person_was_seen = person_is_seen
        if perception.spoken_to:
            self.pleasure += 0.1
            self.energy += 0.2
        if perception.petted:
            self.pleasure += 0.35 * seconds
        if perception.loud_noise:
            self.pleasure -= 0.45
            self.energy = 1.0
            self._surprise_left = SURPRISE_DURATION
        self.pleasure = clamp(self.pleasure, -1.0, 1.0)
        self.energy = clamp(self.energy, 0.0, 1.0)

    def _wanted_emotion(self) -> Emotion:
        if self._surprise_left > 0:
            return Emotion.SURPRISED
        if self.pleasure < -0.25:
            return Emotion.SCARED
        if self.pleasure > 0.45:
            return Emotion.HAPPY
        if self.energy < 0.2:
            return Emotion.DROWSY
        if self.energy > 0.5:
            return Emotion.CURIOUS
        return Emotion.CALM
