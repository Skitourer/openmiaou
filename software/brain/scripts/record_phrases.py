"""Record the robot's phrases with a Piper voice, to run again when a text changes.

Piper is under GPL-3.0 and this project under MIT: Piper is only started as a separate
program, and the robot plays the resulting files without it.
"""

import argparse
import json
import subprocess
import tempfile
import wave
from array import array
from pathlib import Path
from typing import Final

from openmiaou.limits import MAX_SOUND_LEVEL
from openmiaou.translations import load_texts
from openmiaou.voice import Phrase

PIPER: Final = ("uvx", "--from", "piper-tts==1.9.2", "piper")
# Higher and slightly faster than the original voice, chosen by ear for a small character.
# The file is read faster than it was made, so Piper first speaks slower to compensate.
PITCH: Final = 1.22
SPEED: Final = 1.05
RECORDINGS: Final = Path(__file__).parents[1] / "src" / "openmiaou" / "recordings"


def record(model: Path, text: str, output: Path) -> None:
    """Record one text with the robot's voice."""
    with tempfile.TemporaryDirectory() as folder:
        text_file = Path(folder, "text.txt")
        text_file.write_text(text, encoding="utf-8")
        raw = Path(folder, "raw.wav")
        subprocess.run(  # noqa: S603 - fixed program, no shell
            [
                *PIPER,
                *("--model", str(model), "--length-scale", str(PITCH / SPEED)),
                *("--input-file", str(text_file), "--output-file", str(raw)),
            ],
            check=True,
        )
        with wave.open(str(raw), "rb") as source:
            rate = source.getframerate()
            samples = array("h", source.readframes(source.getnframes()))
    gain = MAX_SOUND_LEVEL * 32767 / max(abs(sample) for sample in samples)
    with wave.open(str(output), "wb") as target:
        target.setnchannels(1)
        target.setsampwidth(2)
        target.setframerate(round(rate * PITCH))
        target.writeframes(array("h", (int(sample * gain) for sample in samples)).tobytes())


def main() -> None:
    """Record every phrase of a language."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("language", help="for example fr")
    parser.add_argument("model", type=Path, help="Piper voice, .onnx file next to its .json")
    arguments = parser.parse_args()
    texts = load_texts(arguments.language)
    folder = RECORDINGS / arguments.language
    folder.mkdir(parents=True, exist_ok=True)
    for phrase in Phrase:
        record(arguments.model, texts[phrase], folder / f"{phrase}.wav")
    spoken = {phrase.value: texts[phrase] for phrase in Phrase}
    content = json.dumps(spoken, ensure_ascii=False, indent=2)
    (folder / "texts.json").write_text(content + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
