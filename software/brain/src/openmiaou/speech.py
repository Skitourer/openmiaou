"""Phrases recorded in advance by scripts/record_phrases.py."""

from importlib.resources import files

from openmiaou.voice import Phrase


def load_recordings(language: str) -> dict[Phrase, bytes]:
    """Return the WAV files of a language, or nothing if it has no recorded voice."""
    folder = files("openmiaou").joinpath("recordings", language)
    if not folder.is_dir():
        return {}
    return {phrase: folder.joinpath(f"{phrase}.wav").read_bytes() for phrase in Phrase}
