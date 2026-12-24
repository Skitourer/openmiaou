"""Messages between the Raspberry Pi and the head board, described in docs/head-protocol.md."""

import struct
from binascii import crc_hqx
from dataclasses import dataclass
from typing import Final

from openmiaou.head import HeadState

FACE_TYPE: Final = 0x01
STATUS_TYPE: Final = 0x81
# Type, sequence, eye yaw and pitch, lids and pupil, ears, flags. Low byte first, no padding.
FACE_FORMAT: Final = struct.Struct("<BBhhBBBhhB")
STATUS_FORMAT: Final = struct.Struct("<BBBH")
CRC_FORMAT: Final = struct.Struct("<H")
MAX_FRAME: Final = 24  # bytes


class InvalidFrameError(ValueError):
    """The bytes received are not a valid message."""


@dataclass(frozen=True)
class HeadStatus:
    """What the head board reports."""

    last_sequence: int
    touched: bool
    link_lost: bool
    rejected_frames: int


def encode_face(state: HeadState, sequence: int) -> bytes:
    """Return the message that makes the head board show a state."""
    expression, eyes = state.expression, state.gaze.eyes
    return _encode(
        FACE_FORMAT.pack(
            FACE_TYPE,
            sequence % 256,
            round(eyes.yaw * 100),
            round(eyes.pitch * 100),
            round(expression.upper_lid * 255),
            round(expression.lower_lid * 255),
            round(expression.pupil * 255),
            round(expression.ear_left * 100),
            round(expression.ear_right * 100),
            int(state.recording_indicator),
        )
    )


def decode_status(frame: bytes) -> HeadStatus:
    """Read a status message, without its final zero."""
    data = _decode(frame)
    if len(data) != STATUS_FORMAT.size or data[0] != STATUS_TYPE:
        raise InvalidFrameError("not a status message")
    _, sequence, flags, rejected = STATUS_FORMAT.unpack(data)
    return HeadStatus(sequence, bool(flags & 1), bool(flags & 2), rejected)


def _encode(data: bytes) -> bytes:
    # Consistent Overhead Byte Stuffing: zeros are replaced by the distance to the next one,
    # so that a zero only ever marks the end. Messages are too short to need longer blocks.
    protected = data + CRC_FORMAT.pack(crc_hqx(data, 0xFFFF))
    blocks = protected.split(b"\0")
    return b"".join(bytes([len(block) + 1]) + block for block in blocks) + b"\0"


def _decode(frame: bytes) -> bytes:
    if not 0 < len(frame) <= MAX_FRAME:
        raise InvalidFrameError("wrong length")
    blocks: list[bytes] = []
    position = 0
    while position < len(frame):
        size = frame[position]
        block = frame[position + 1 : position + size]
        if size == 0 or len(block) != size - 1:
            raise InvalidFrameError("wrong block")
        blocks.append(block)
        position += size
    protected = b"\0".join(blocks)
    data, received = protected[: -CRC_FORMAT.size], protected[-CRC_FORMAT.size :]
    if len(received) != CRC_FORMAT.size or CRC_FORMAT.unpack(received)[0] != crc_hqx(data, 0xFFFF):
        raise InvalidFrameError("wrong checksum")
    return data
