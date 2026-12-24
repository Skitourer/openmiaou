"""Both programs together. Skipped unless OPENMIAOU_HEAD_PREVIEW gives the head program."""

import os
from collections.abc import Iterator
from pathlib import Path

import pytest

from openmiaou.head import Head
from openmiaou.perception import Command, Perception
from openmiaou.simulator.head_board import (
    PICTURE_SIZE,
    HeadBoardStoppedError,
    SimulatedHeadBoard,
)

PROGRAM = os.environ.get("OPENMIAOU_HEAD_PREVIEW")
INDICATOR = (23 * 240 + 120) * 2  # middle of the orange dot
LID = (120 * 240 + 10) * 2


@pytest.fixture
def head_board() -> Iterator[SimulatedHeadBoard]:
    if PROGRAM is None:
        pytest.skip("OPENMIAOU_HEAD_PREVIEW is not set")
    board = SimulatedHeadBoard(Path(PROGRAM))
    yield board
    board.stop()


def pixel(picture: bytes, position: int) -> int:
    return int.from_bytes(picture[position : position + 2], "little")


def test_head_board_draws_what_the_brain_decides(head_board: SimulatedHeadBoard) -> None:
    head = Head(1)
    awake = head_board.show(head.step(Perception(), 0.03))
    assert len(awake) == PICTURE_SIZE
    assert pixel(awake, INDICATOR) == 0xFCE3
    state = head.step(Perception(command=Command.SLEEP), 0.03)
    for _ in range(30):
        state = head.step(Perception(), 0.03)
    asleep = head_board.show(state)
    assert pixel(asleep, INDICATOR) == pixel(asleep, LID) == 0xC637


def test_stopped_program_is_reported(head_board: SimulatedHeadBoard) -> None:
    head_board.stop()
    with pytest.raises(HeadBoardStoppedError):
        head_board.show(Head(1).step(Perception(), 0.03))
