"""Translated texts, one JSON file per language in the locales folder."""

import json
from importlib.resources import files
from typing import Final, cast

LANGUAGES: Final = tuple(
    sorted(
        entry.name.removesuffix(".json")
        for entry in files("openmiaou").joinpath("locales").iterdir()
        if entry.name.endswith(".json")
    )
)


def load_texts(language: str) -> dict[str, str]:
    """Return the texts of a language, by identifier."""
    if language not in LANGUAGES:
        raise ValueError(f"unknown language {language!r}, expected one of {', '.join(LANGUAGES)}")
    file = files("openmiaou").joinpath("locales", f"{language}.json")
    return cast(dict[str, str], json.loads(file.read_text(encoding="utf-8")))
