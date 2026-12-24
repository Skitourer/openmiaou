"""Find faces in a picture with the YuNet model, on this machine only (requirement D4)."""

from importlib.resources import files
from typing import Final

import cv2
import numpy as np
from numpy.typing import NDArray

from openmiaou.people import Face

MODEL: Final = "face_detection_yunet_2023mar.onnx"
MIN_SCORE: Final = 0.7


class FaceDetector:
    """Face detector for pictures of one size. Not to be shared between threads."""

    def __init__(self, width: int, height: int) -> None:
        model = files("openmiaou").joinpath("models", MODEL).read_bytes()
        self._detector = cv2.FaceDetectorYN.create(
            "onnx",
            np.frombuffer(model, np.uint8),
            np.empty(0, np.uint8),
            (width, height),
            MIN_SCORE,
        )

    def find(self, picture: NDArray[np.uint8]) -> list[Face]:
        """Return the faces of a picture given as rows of blue, green and red pixels."""
        _, rows = self._detector.detect(picture)
        # Each row: box (x, y, width, height), then both eyes (x, y), nose, mouth and score.
        # OpenCV returns None, not an empty table, when there is no face.
        found: list[list[float]] = [] if rows is None else rows.tolist()  # pyright: ignore
        return [
            Face(x=(row[4] + row[6]) / 2, y=(row[5] + row[7]) / 2, width=row[2]) for row in found
        ]
