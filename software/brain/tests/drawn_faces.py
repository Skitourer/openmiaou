"""Pictures of drawn faces: no photograph of anyone is needed."""

import cv2
import numpy as np
from numpy.typing import NDArray

from openmiaou.people import Face

Colour = tuple[int, int, int]


def draw_faces(faces: list[Face], width: int = 640, height: int = 360) -> NDArray[np.uint8]:
    """Return a picture with these faces, in blue, green and red."""
    picture = np.full((height, width, 3), (200, 205, 200), np.uint8)
    for face in faces:
        _draw_face(picture, face)
    return picture


def _draw_face(picture: NDArray[np.uint8], face: Face) -> None:
    unit = face.width / 1.44

    def oval(x: float, y: float, wide: float, high: float, colour: Colour) -> None:
        center = (round(face.x + x * unit), round(face.y + (y + 0.12) * unit))
        axes = (max(1, round(wide * unit)), max(1, round(high * unit)))
        cv2.ellipse(picture, center, axes, 0, 0, 360, colour, -1, cv2.LINE_AA)

    oval(0, -0.15, 0.85, 1.1, (30, 40, 60))  # hair
    oval(0, 0, 0.72, 0.95, (150, 180, 225))
    for side in (-1, 1):
        oval(side * 0.3, -0.12, 0.14, 0.08, (245, 245, 245))
        oval(side * 0.3, -0.12, 0.07, 0.08, (40, 40, 50))
        oval(side * 0.3, -0.3, 0.17, 0.035, (40, 50, 70))
    oval(0, 0.14, 0.05, 0.18, (125, 155, 205))  # nose
    oval(0, 0.52, 0.26, 0.07, (90, 90, 190))  # mouth
