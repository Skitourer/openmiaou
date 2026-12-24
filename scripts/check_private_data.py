"""Fail when a committed text file contains data that must stay private."""

import re
import subprocess
import sys
from pathlib import Path

SKIPPED = {
    # This file and its test contain the forbidden patterns on purpose.
    "scripts/check_private_data.py",
    "scripts/test_check_private_data.py",
    # Licence of another project, to be kept word for word with the public address of its author.
    "software/brain/src/openmiaou/models/LICENSE",
}
PATTERNS = {
    "absolute local path": re.compile(r"(?<![\w.])/(?:home|root|mnt|Users)/\w|[A-Z]:\\Users\\\w"),
    "e-mail address": re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com)[\w-]+\.[a-z]{2,}\b(?!\()"),
    "private network address": re.compile(
        r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"
    ),
    "private Claude page": re.compile(r"claude\.ai/(?:artifact|code|chat|project)"),
}


def find_private_data(text: str) -> list[tuple[int, str]]:
    """Return the line number and kind of each private item in the text."""
    return [
        (number, kind)
        for number, line in enumerate(text.splitlines(), 1)
        for kind, pattern in PATTERNS.items()
        if pattern.search(line)
    ]


def main() -> int:
    """Check every tracked or new file of the repository."""
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        check=True,
        capture_output=True,
        text=True,
    )
    failed = False
    for name in filter(None, listing.stdout.split("\0")):
        path = Path(name)
        if name in SKIPPED or not path.is_file():
            continue
        content = path.read_bytes()
        if b"\0" in content:
            continue
        for number, kind in find_private_data(content.decode("utf-8", errors="replace")):
            print(f"{name}:{number}: {kind}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
