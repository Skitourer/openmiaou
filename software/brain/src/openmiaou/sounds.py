"""Cat sounds computed from scratch: no recording, so no licence to respect."""

import io
import math
import random
import sys
import wave
from array import array
from collections.abc import Callable
from itertools import pairwise
from typing import Final

from openmiaou.limits import MAX_SOUND_LEVEL
from openmiaou.voice import PURR_PERIOD, Sound

SAMPLE_RATE: Final = 16_000  # hertz

type Curve = tuple[tuple[float, float], ...]

# Curves are (instant from 0 to 1, value). Mouth closed, open, then closed: "mi-a-ou".
MEOW_PITCH: Final[Curve] = ((0, 480), (0.25, 720), (0.6, 640), (1, 400))
MEOW_FORMANT: Final[Curve] = ((0, 900), (0.35, 1900), (0.7, 1300), (1, 600))
TRILL_PITCH: Final[Curve] = ((0, 420), (0.7, 620), (1, 760))
TRILL_FORMANT: Final[Curve] = ((0, 800), (1, 1500))


def synthesize(sound: Sound) -> list[float]:
    """Return the samples of a sound, never above the sound limit."""
    match sound:
        case Sound.MEOW:
            samples = _voiced(0.8, MEOW_PITCH, MEOW_FORMANT, lambda _: 1.0)
        case Sound.TRILL:
            samples = _voiced(0.45, TRILL_PITCH, TRILL_FORMANT, _trill_flutter)
        case Sound.PURR:
            samples = _purr()
    peak = max(abs(sample) for sample in samples)
    return [sample * MAX_SOUND_LEVEL / peak for sample in samples]


def to_wav(samples: list[float]) -> bytes:
    """Encode samples as a 16-bit mono WAV file."""
    data = array("h", (round(sample * 32767) for sample in samples))
    if sys.byteorder == "big":
        data.byteswap()
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(SAMPLE_RATE)
        file.writeframes(data.tobytes())
    return buffer.getvalue()


def _voiced(
    duration: float, pitch: Curve, formant: Curve, flutter: Callable[[float], float]
) -> list[float]:
    count = round(duration * SAMPLE_RATE)
    samples: list[float] = []
    phase = 0.0
    for index in range(count):
        instant = index / count
        frequency = _read(pitch, instant)
        phase += math.tau * frequency / SAMPLE_RATE
        resonance = _read(formant, instant)
        value = sum(
            math.sin(rank * phase) * _harmonic_level(rank * frequency, resonance) / rank**0.5
            for rank in range(1, 9)
        )
        envelope = min(1.0, instant / 0.1, (1 - instant) / 0.35)
        samples.append(value * envelope * flutter(index / SAMPLE_RATE))
    return samples


def _harmonic_level(frequency: float, resonance: float) -> float:
    return 0.08 + math.exp(-(((frequency - resonance) / 500) ** 2))


def _trill_flutter(time: float) -> float:
    return 0.65 + 0.35 * math.sin(math.tau * 24 * time)


def _purr() -> list[float]:
    # A cat purrs at about 25 pulses per second. Whole cycles, so that purrs can be chained.
    generator = random.Random(1)  # noqa: S311 - noise, not a secret
    samples: list[float] = []
    smooth = 0.0
    for index in range(round(PURR_PERIOD * SAMPLE_RATE)):
        time = index / SAMPLE_RATE
        smooth += 0.12 * (generator.uniform(-1, 1) - smooth)
        pulse = max(0.0, math.sin(math.tau * 25 * time)) ** 2
        breath = 0.6 + 0.4 * math.sin(math.tau * time / PURR_PERIOD - math.pi / 2)
        samples.append((smooth + 0.25 * math.sin(math.tau * 150 * time)) * pulse * breath)
    return samples


def _read(curve: Curve, instant: float) -> float:
    for (start, first), (end, last) in pairwise(curve):
        if instant <= end:
            return first + (last - first) * (instant - start) / (end - start)
    return curve[-1][1]
