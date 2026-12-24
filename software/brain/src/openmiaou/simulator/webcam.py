"""Pictures of the webcam sent by the page: used at once, never written anywhere."""

import threading
from typing import Final

import numpy as np

from openmiaou.face_detector import FaceDetector
from openmiaou.people import Camera, Face, PersonTracker, Sighting
from openmiaou.perception import Direction

# Size of the pictures sent by webcam.js, 4 bytes per pixel. The angle of view is the one of the
# robot's camera (Camera Module 3); most webcams are close to it.
CAMERA: Final = Camera(width=640, height=360, view=66.0)
PICTURE_SIZE: Final = CAMERA.width * CAMERA.height * 4
# A webcam does not turn with the simulated neck: it always looks ahead.
AHEAD: Final = Direction(0.0, 0.0)
# After a longer pause, people have moved: the search starts again.
MAX_PAUSE: Final = 2.0  # seconds


class Webcam:
    """Find the person to look at in the pictures of the webcam."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._detector = FaceDetector(CAMERA.width, CAMERA.height)
        self._tracker = PersonTracker()
        self._last_picture = 0.0

    def look(self, pixels: bytes, now: float) -> tuple[list[Face], Direction | None]:
        """Return the faces of a picture in RGBA, and the person to look at."""
        rgba = np.frombuffer(pixels, np.uint8).reshape(CAMERA.height, CAMERA.width, 4)
        with self._lock:
            if now - self._last_picture > MAX_PAUSE:
                self._tracker = PersonTracker()
            faces = self._detector.find(np.ascontiguousarray(rgba[:, :, 2::-1]))
            sightings = [Sighting(CAMERA.direction(face, AHEAD), face.width) for face in faces]
            person = self._tracker.step(sightings, now - self._last_picture)
            self._last_picture = now
        return faces, person
