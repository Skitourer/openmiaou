"""Head of the robot: one step turns perceptions into a pose and a voice."""

import random
from dataclasses import dataclass, replace

from openmiaou.emotion import Emotion, Mood
from openmiaou.expression import Blinker, Expression, Face
from openmiaou.gaze import Gaze, GazeController
from openmiaou.limits import clamp
from openmiaou.perception import Perception
from openmiaou.privacy import PrivacyMode
from openmiaou.voice import Utterance, Voice

# A longer step (computer paused, debugger) is shortened, so that nothing jumps.
MAX_STEP = 0.1  # seconds


@dataclass(frozen=True)
class HeadState:
    """Everything the head shows, does and says at one instant."""

    emotion: Emotion
    expression: Expression
    gaze: Gaze
    mode: PrivacyMode
    # Requirement D5: shown to people whenever the camera or the microphone may work.
    recording_indicator: bool
    utterance: Utterance | None


class Head:
    """Combine mood, face, gaze, voice and privacy."""

    def __init__(self, seed: int | None = None) -> None:
        generator = random.Random(seed)  # noqa: S311 - behaviour, not a secret
        self._mode = PrivacyMode()
        self._mood = Mood()
        self._face = Face()
        self._blinker = Blinker(generator)
        self._gaze = GazeController(generator)
        self._voice = Voice()

    @property
    def mode(self) -> PrivacyMode:
        """Current privacy mode, to be applied to the real camera and microphone."""
        return self._mode

    def step(self, perception: Perception, seconds: float) -> HeadState:
        """Advance the head by a short time."""
        seconds = clamp(seconds, 0.0, MAX_STEP)
        before = self._mode
        self._mode = before.after(perception.command)
        # Second barrier: even if a driver keeps sending, nothing is used in these modes.
        if not self._mode.camera_and_microphone_on:
            perception = perception.without_camera_and_microphone()
        emotion = self._mood.step(perception, seconds)
        if self._mode.asleep:
            emotion = Emotion.ASLEEP
        opening = self._blinker.step(emotion, seconds)
        expression = self._face.step(emotion, seconds)
        return HeadState(
            emotion=emotion,
            expression=replace(expression, upper_lid=expression.upper_lid * opening),
            gaze=self._gaze.step(perception.person, emotion, seconds),
            mode=self._mode,
            recording_indicator=self._mode.camera_and_microphone_on,
            utterance=self._voice.step(perception, before, self._mode, seconds),
        )
