from dataclasses import replace

import pytest

from openmiaou.expression import Expression
from openmiaou.gaze import Gaze
from openmiaou.head import Head
from openmiaou.head_link import HeadStatus, InvalidFrameError, decode_status, encode_face
from openmiaou.perception import Direction, Perception

# Same messages as in software/head-board/host/tests/protocol_test.cpp: both sides must agree.
FACE = bytes.fromhex("08 01 07 c4 09 f8 f8 ff 09 80 e6 fb b8 0b 01 a8 f8 00")
STATUS = bytes.fromhex("02 81 06 01 02 01 fe d8")


def test_face_is_encoded_as_the_head_board_expects() -> None:
    state = replace(
        Head(1).step(Perception(), 0.0),
        expression=Expression(1.0, 0.0, 0.5, -10.5, 30.0),
        gaze=Gaze(Direction(0, 0), Direction(25, -18)),
        recording_indicator=True,
    )
    assert encode_face(state, 7) == FACE
    assert encode_face(state, 7 + 256) == FACE


def test_status_is_read() -> None:
    assert decode_status(STATUS) == HeadStatus(0, True, False, 258)


def test_damaged_status_is_refused() -> None:
    for bit in range(len(STATUS) * 8):
        damaged = bytearray(STATUS)
        damaged[bit // 8] ^= 1 << bit % 8
        with pytest.raises(InvalidFrameError):
            decode_status(bytes(damaged))


@pytest.mark.parametrize("frame", [b"", b"\x01", b"\x02", b"\xff" * 25, FACE[:-1]])
def test_other_bytes_are_refused(frame: bytes) -> None:
    with pytest.raises(InvalidFrameError):
        decode_status(frame)
