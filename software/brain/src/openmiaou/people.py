"""From the faces seen by the camera to the one person the robot looks at.

Only places are used: nobody is recognised, and no picture is kept.
"""

import math
from dataclasses import dataclass
from typing import Final

from openmiaou.limits import clamp
from openmiaou.perception import Direction

# Project choices, to be tuned with the real camera.
MAX_MOVE: Final = 15.0  # degrees between two pictures; further away, it is someone else
HOLD_TIME: Final = 1.0  # seconds during which a hidden face is still looked at
CLOSER_RATIO: Final = 1.5  # how much larger another face must look to attract the robot
CLOSER_TIME: Final = 1.0  # seconds
SMOOTHING_TIME: Final = 0.15  # seconds
MAX_STEP: Final = 0.5  # seconds


@dataclass(frozen=True)
class Face:
    """Face in a picture, in pixels: the point between the eyes, and the width."""

    x: float
    y: float
    width: float


@dataclass(frozen=True)
class Camera:
    """Size of the pictures, in pixels, and horizontal angle of view, in degrees."""

    width: int
    height: int
    view: float

    def direction(self, face: Face, neck: Direction) -> Direction:
        """Return where a face is from the body, for the neck angles when the picture was taken."""
        # The camera of the head sees the robot's left on the left of its pictures.
        focal = self.width / 2 / math.tan(math.radians(self.view / 2))
        left = (self.width / 2 - face.x) / focal
        up = (self.height / 2 - face.y) / focal
        # The neck turns the head around the body, then tilts it.
        pitch = math.radians(neck.pitch)
        forward = math.cos(pitch) - up * math.sin(pitch)
        up = math.sin(pitch) + up * math.cos(pitch)
        return Direction(
            neck.yaw + math.degrees(math.atan2(left, forward)),
            math.degrees(math.atan2(up, math.hypot(left, forward))),
        )


@dataclass(frozen=True)
class Sighting:
    """Someone seen in a picture: where from the body, and how large the face looks."""

    direction: Direction
    size: float


class PersonTracker:
    """Choose one person, stay with them, and point smoothly at them."""

    def __init__(self) -> None:
        self._followed: Direction | None = None
        self._pointed: Direction | None = None
        self._newcomer: Direction | None = None
        self._missing = 0.0
        self._closer = 0.0

    def step(self, sightings: list[Sighting], seconds: float) -> Direction | None:
        """Take a new picture into account and return where to look, if there is someone."""
        seconds = clamp(seconds, 0.0, MAX_STEP)
        largest = max(sightings, key=lambda sighting: sighting.size, default=None)
        if self._followed is None or self._pointed is None:
            return self._welcome(largest)
        current = _nearest(sightings, self._followed)
        if current is None or largest is None:
            return self._wait(largest, seconds)
        self._missing = 0.0
        if self._is_attracted(largest, current, seconds):
            current = largest
        self._followed = current.direction
        self._pointed = _smooth(self._pointed, current.direction, seconds)
        return self._pointed

    def _welcome(self, largest: Sighting | None) -> Direction | None:
        # Seen twice in the same place: a mistake of the detector rarely lasts two pictures.
        previous = self._newcomer
        self._newcomer = largest.direction if largest else None
        if largest and previous and _distance(previous, largest.direction) <= MAX_MOVE:
            self._followed = self._pointed = largest.direction
            self._missing = self._closer = 0.0
        return self._pointed

    def _wait(self, largest: Sighting | None, seconds: float) -> Direction | None:
        self._missing += seconds
        if self._missing >= HOLD_TIME:
            self._followed = self._pointed = None
            self._newcomer = largest.direction if largest else None
        return self._pointed

    def _is_attracted(self, largest: Sighting, current: Sighting, seconds: float) -> bool:
        if largest.size < CLOSER_RATIO * current.size:
            self._closer = 0.0
            return False
        self._closer += seconds
        if self._closer < CLOSER_TIME:
            return False
        self._closer = 0.0
        return True


def _nearest(sightings: list[Sighting], place: Direction) -> Sighting | None:
    near = [one for one in sightings if _distance(one.direction, place) <= MAX_MOVE]
    return min(near, key=lambda one: _distance(one.direction, place), default=None)


def _distance(one: Direction, other: Direction) -> float:
    return math.hypot(one.yaw - other.yaw, one.pitch - other.pitch)


def _smooth(pointed: Direction, seen: Direction, seconds: float) -> Direction:
    share = 1.0 - math.exp(-seconds / SMOOTHING_TIME)
    return Direction(
        pointed.yaw + (seen.yaw - pointed.yaw) * share,
        pointed.pitch + (seen.pitch - pointed.pitch) * share,
    )
