"""Simulated head running in real time, fed by the page."""

import threading
import time
from dataclasses import asdict, dataclass, replace
from typing import Final, cast

from openmiaou.head import Head, HeadState
from openmiaou.limits import clamp
from openmiaou.perception import Command, Direction, Perception

STEPS_PER_SECOND: Final = 30
# If the page closes while someone is petting or visible, they are forgotten after this time.
PAGE_TIMEOUT: Final = 3.0  # seconds
# Without a new picture for this time, the webcam is considered stopped.
WEBCAM_TIMEOUT: Final = 1.0  # seconds
VIEW_YAW: Final = 90.0
VIEW_PITCH: Final = 45.0
FIELDS: Final = {"person", "petted", "loud_noise", "spoken_to", "command"}


class InvalidStimulusError(ValueError):
    """The page sent something that is not a stimulus."""


def parse_stimulus(data: object) -> Perception:
    """Validate the JSON sent by the page."""
    if not isinstance(data, dict):
        raise InvalidStimulusError("expected an object")
    fields = cast(dict[str, object], data)
    if unknown := fields.keys() - FIELDS:
        raise InvalidStimulusError(f"unknown fields: {len(unknown)}")
    command = fields.get("command")
    try:
        parsed_command = None if command is None else Command(cast(str, command))
    except ValueError as error:
        raise InvalidStimulusError("unknown command") from error
    return Perception(
        person=_parse_direction(fields.get("person")),
        petted=_parse_flag(fields, "petted"),
        loud_noise=_parse_flag(fields, "loud_noise"),
        spoken_to=_parse_flag(fields, "spoken_to"),
        command=parsed_command,
    )


def _parse_flag(fields: dict[str, object], name: str) -> bool:
    value = fields.get(name, False)
    if not isinstance(value, bool):
        raise InvalidStimulusError(f"{name} must be true or false")
    return value


def _parse_direction(data: object) -> Direction | None:
    if data is None:
        return None
    if not isinstance(data, dict):
        raise InvalidStimulusError("person must be an object")
    angles = cast(dict[str, object], data)
    yaw, pitch = angles.get("yaw"), angles.get("pitch")
    if type(yaw) not in (int, float) or type(pitch) not in (int, float):
        raise InvalidStimulusError("yaw and pitch must be numbers")
    yaw, pitch = cast(float, yaw), cast(float, pitch)
    # Written so that NaN, which Python's JSON reader accepts, is refused too.
    if not (abs(yaw) <= 360 and abs(pitch) <= 360):
        raise InvalidStimulusError("yaw and pitch must be angles")
    return Direction(
        clamp(yaw, -VIEW_YAW, VIEW_YAW),
        clamp(pitch, -VIEW_PITCH, VIEW_PITCH),
    )


@dataclass(frozen=True)
class Snapshot:
    """State of the head with the number of its last utterance."""

    state: HeadState
    utterance_number: int
    sound: str | None
    phrase: str | None

    def to_json(self) -> dict[str, object]:
        """Return the data sent to the page."""
        data = asdict(self.state)
        data["utterance"] = {
            "number": self.utterance_number,
            "sound": self.sound,
            "phrase": self.phrase,
        }
        return data


class Session:
    """Thread-safe head. Lasting stimuli stay until changed, brief ones are used once."""

    def __init__(self, head: Head) -> None:
        self._head = head
        self._changed = threading.Condition()
        self._lasting = Perception()
        self._pending: list[Perception] = []
        self._last_message = 0.0
        self._seen: Direction | None = None
        self._last_picture: float | None = None
        self._snapshot = Snapshot(head.step(Perception(), 0.0), 0, None, None)

    def receive(self, stimulus: Perception, now: float) -> None:
        """Take a stimulus sent by the page into account."""
        with self._changed:
            self._last_message = now
            self._lasting = Perception(person=stimulus.person, petted=stimulus.petted)
            if stimulus.command or stimulus.loud_noise or stimulus.spoken_to:
                self._pending.append(stimulus)
                # A page cannot make the queue grow without limit; commands are never dropped.
                while len(self._pending) > STEPS_PER_SECOND and self._drop_oldest_event():
                    pass

    @property
    def camera_allowed(self) -> bool:
        """Tell whether pictures may be used now."""
        with self._changed:
            return self._head.mode.camera_and_microphone_on

    def see(self, person: Direction | None, now: float) -> None:
        """Take the person found by the webcam into account, instead of the pointer."""
        with self._changed:
            self._seen = person
            self._last_picture = now

    def step(self, now: float, seconds: float) -> Snapshot:
        """Advance the head once."""
        with self._changed:
            if now - self._last_message > PAGE_TIMEOUT:
                self._lasting = Perception()
            perception = self._lasting
            if self._last_picture is not None and now - self._last_picture <= WEBCAM_TIMEOUT:
                perception = replace(perception, person=self._seen)
            if self._pending:
                event = self._pending.pop(0)
                perception = replace(
                    perception,
                    loud_noise=event.loud_noise,
                    spoken_to=event.spoken_to,
                    command=event.command,
                )
            state = self._head.step(perception, seconds)
            self._snapshot = self._next_snapshot(state)
            self._changed.notify_all()
            return self._snapshot

    def wait_for_step(self) -> Snapshot:
        """Wait for the next step and return its snapshot."""
        with self._changed:
            self._changed.wait(timeout=1.0)
            return self._snapshot

    def run(self) -> None:
        """Advance the head in real time, forever."""
        last = time.monotonic()
        while True:
            time.sleep(1 / STEPS_PER_SECOND)
            now = time.monotonic()
            self.step(now, now - last)
            last = now

    def _next_snapshot(self, state: HeadState) -> Snapshot:
        last = self._snapshot
        if state.utterance is None:
            return replace(last, state=state)
        return Snapshot(
            state, last.utterance_number + 1, state.utterance.sound, state.utterance.phrase
        )

    def _drop_oldest_event(self) -> bool:
        for index, event in enumerate(self._pending):
            if event.command is None:
                del self._pending[index]
                return True
        return False
