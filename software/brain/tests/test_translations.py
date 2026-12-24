import pytest

from openmiaou.emotion import Emotion
from openmiaou.translations import LANGUAGES, load_texts
from openmiaou.voice import Phrase, Sound


def test_languages_have_the_same_texts() -> None:
    assert LANGUAGES == ("en", "fr")
    english = load_texts("en")
    for language in LANGUAGES:
        assert load_texts(language).keys() == english.keys()


def test_every_phrase_emotion_and_sound_has_a_text() -> None:
    needed = {*Phrase}
    needed |= {f"emotion.{emotion}" for emotion in Emotion}
    needed |= {f"sound.{sound}" for sound in Sound}
    assert needed <= load_texts("en").keys()


def test_unknown_language_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown language"):
        load_texts("../en")
