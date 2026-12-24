"""What the robot perceives and is told at one instant."""

from dataclasses import dataclass, replace
from enum import StrEnum


class Command(StrEnum):
    """Deliberate order given by a person."""

    SLEEP = "sleep"
    WAKE = "wake"
    GUEST_ON = "guest_on"
    GUEST_OFF = "guest_off"


@dataclass(frozen=True)
class Direction:
    """Direction in degrees from the body: yaw to the robot's left, pitch upwards."""

    yaw: float
    pitch: float


@dataclass(frozen=True)
class Perception:
    """Inputs of one step, already interpreted: no image and no sound recording."""

    person: Direction | None = None
    loud_noise: bool = False
    spoken_to: bool = False
    petted: bool = False
    command: Command | None = None

    def without_camera_and_microphone(self) -> "Perception":
        """Return only what the touch pad and the commands provide."""
        return replace(self, person=None, loud_noise=False, spoken_to=False)
