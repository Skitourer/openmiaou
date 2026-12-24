import io
import wave

import pytest

from openmiaou.limits import MAX_SOUND_LEVEL
from openmiaou.sounds import SAMPLE_RATE, synthesize, to_wav
from openmiaou.voice import Sound


@pytest.mark.parametrize("sound", Sound)
def test_sound_stays_below_the_limit(sound: Sound) -> None:
    samples = synthesize(sound)
    assert max(map(abs, samples)) <= MAX_SOUND_LEVEL + 1e-9
    assert abs(samples[0]) < 0.02
    assert abs(samples[-1]) < 0.02


def test_wav_can_be_read_back() -> None:
    with wave.open(io.BytesIO(to_wav([0.0, 0.5, -0.5]))) as file:
        assert file.getframerate() == SAMPLE_RATE
        assert file.getnframes() == 3
