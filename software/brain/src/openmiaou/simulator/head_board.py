"""Program of the head board running on this computer, to show the eyes it really draws."""

import subprocess
from pathlib import Path
from typing import Final

from openmiaou.head import HeadState
from openmiaou.head_link import encode_face

# Same size as kEyeSize in software/head-board, 2 bytes per pixel.
PICTURE_SIZE: Final = 240 * 240 * 2


class HeadBoardStoppedError(RuntimeError):
    """The head program has stopped."""


class SimulatedHeadBoard:
    """Send faces to the head program and read the pictures it draws."""

    def __init__(self, program: Path) -> None:
        self._process = subprocess.Popen(  # noqa: S603 - program chosen by the user, no shell
            [str(program)], stdin=subprocess.PIPE, stdout=subprocess.PIPE
        )
        self._sequence = 0

    def show(self, state: HeadState) -> bytes:
        """Return the picture of an eye for a state, in RGB565 with the low byte first."""
        if self._process.stdin is None or self._process.stdout is None:
            raise HeadBoardStoppedError("the head program has no input or output")
        try:
            self._process.stdin.write(encode_face(state, self._sequence))
            self._process.stdin.flush()
        except (OSError, ValueError) as error:  # ValueError: already closed
            raise HeadBoardStoppedError("the head program has stopped") from error
        self._sequence += 1
        picture = self._process.stdout.read(PICTURE_SIZE)
        if len(picture) != PICTURE_SIZE:
            raise HeadBoardStoppedError("the head program has stopped")
        return picture

    def stop(self) -> None:
        """Stop the head program."""
        self._process.terminate()
        self._process.communicate()
