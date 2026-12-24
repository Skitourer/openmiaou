# ADR 0002: phrases recorded in advance

_Accepted on 24 December 2026_

## Context

The robot must speak without the internet ([requirement D4](../safety-requirements.md)). In this version it only says a few fixed phrases. The chosen voice is the French "siwis" voice of Piper, raised in pitch.

## Decision

- Phrases are recorded on a computer by `software/brain/scripts/record_phrases.py`, and the WAV files are committed.
- Piper is only started as a separate program. It is not a dependency of the robot.

## Consequences

- No delay, no computation and no voice model on the Raspberry Pi.
- The project code stays under MIT, while Piper is under GPL-3.0. The voice requires attribution, given in `NOTICE.md`.
- A changed text must be recorded again: a test checks it.
- Free speech will need a voice engine on the robot, hence another decision.

## Rejected alternatives

- **Piper on the robot now**: useless for fixed phrases, and its speed on the Pi 5 is not measured.
- **Voice of the operating system**: different on each computer.
- **"tom" voice of Piper**: AGPL-3.0 data, too restrictive.
