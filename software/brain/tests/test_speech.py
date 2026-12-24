import io
import json
import wave
from array import array
from importlib.resources import files

from openmiaou.limits import MAX_SOUND_LEVEL
from openmiaou.speech import load_recordings
from openmiaou.translations import load_texts
from openmiaou.voice import Phrase


def test_recordings_stay_below_the_sound_limit() -> None:
    recordings = load_recordings("fr")
    assert recordings.keys() == {*Phrase}
    for content in recordings.values():
        with wave.open(io.BytesIO(content)) as file:
            samples = array("h", file.readframes(file.getnframes()))
            assert 0.5 < file.getnframes() / file.getframerate() < 10
        assert max(map(abs, samples)) <= MAX_SOUND_LEVEL * 32767


def test_recordings_say_the_current_texts() -> None:
    # If this fails, a text changed: run scripts/record_phrases.py again.
    file = files("openmiaou").joinpath("recordings", "fr", "texts.json")
    texts = load_texts("fr")
    assert json.loads(file.read_text(encoding="utf-8")) == {
        phrase.value: texts[phrase] for phrase in Phrase
    }


def test_language_without_recordings_is_allowed() -> None:
    assert load_recordings("en") == {}
