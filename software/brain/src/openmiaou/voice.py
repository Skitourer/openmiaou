"""Choice of sounds and phrases. Phrases are only identifiers: their text is translated."""

from dataclasses import dataclass
from enum import StrEnum
from typing import Final

from openmiaou.perception import Command, Perception
from openmiaou.privacy import PrivacyMode


class Sound(StrEnum):
    """Cat sound."""

    MEOW = "meow"
    TRILL = "trill"
    PURR = "purr"


class Phrase(StrEnum):
    """Identifier of a phrase in the translation files."""

    INTRODUCTION = "phrase.introduction"
    ENJOYS_PETTING = "phrase.enjoys_petting"
    GOOD_NIGHT = "phrase.good_night"
    AWAKE = "phrase.awake"
    GUEST_ON = "phrase.guest_on"
    GUEST_OFF = "phrase.guest_off"


@dataclass(frozen=True)
class Utterance:
    """A sound, then a phrase. Each may be missing."""

    sound: Sound | None = None
    phrase: Phrase | None = None


GREETING_PAUSE: Final = 30.0  # seconds without anyone before greeting again
ANSWER_PAUSE: Final = 2.0
PURR_PERIOD: Final = 2.0  # seconds, length of one purr sound
PETTING_BEFORE_PHRASE: Final = 3.0

COMMAND_PHRASES: Final = {
    Command.SLEEP: Phrase.GOOD_NIGHT,
    Command.WAKE: Phrase.AWAKE,
    Command.GUEST_ON: Phrase.GUEST_ON,
    Command.GUEST_OFF: Phrase.GUEST_OFF,
}


class Voice:
    """Decide what to say, without talking all the time."""

    def __init__(self) -> None:
        self._introduced = False
        self._seconds_without_person = GREETING_PAUSE
        self._seconds_since_answer = ANSWER_PAUSE
        self._seconds_petted = 0.0
        self._purr_left = 0.0
        self._petting_phrase_said = False

    def step(
        self, perception: Perception, before: PrivacyMode, now: PrivacyMode, seconds: float
    ) -> Utterance | None:
        """Return what to say at this instant, if anything."""
        greets = perception.person is not None and self._seconds_without_person >= GREETING_PAUSE
        self._count_time(perception, seconds)
        if perception.command is not None and now != before:
            return Utterance(phrase=COMMAND_PHRASES[perception.command])
        if now.asleep:
            return None
        if greets:
            return self._greeting()
        if perception.spoken_to and self._seconds_since_answer >= ANSWER_PAUSE:
            self._seconds_since_answer = 0.0
            return Utterance(sound=Sound.TRILL)
        if perception.petted:
            return self._petting()
        return None

    def _count_time(self, perception: Perception, seconds: float) -> None:
        if perception.person is None:
            self._seconds_without_person += seconds
        else:
            self._seconds_without_person = 0.0
        self._seconds_since_answer += seconds
        self._purr_left = max(0.0, self._purr_left - seconds)
        if perception.petted:
            self._seconds_petted += seconds
        else:
            self._seconds_petted = 0.0
            self._petting_phrase_said = False

    def _greeting(self) -> Utterance:
        if self._introduced:
            return Utterance(sound=Sound.MEOW)
        # Requirement D7: the robot says clearly that it is a machine.
        self._introduced = True
        return Utterance(sound=Sound.MEOW, phrase=Phrase.INTRODUCTION)

    def _petting(self) -> Utterance | None:
        if self._purr_left > 0:
            return None
        self._purr_left = PURR_PERIOD
        speaks = self._seconds_petted >= PETTING_BEFORE_PHRASE and not self._petting_phrase_said
        self._petting_phrase_said |= speaks
        return Utterance(sound=Sound.PURR, phrase=Phrase.ENJOYS_PETTING if speaks else None)
