# ADR 0001: architecture of the head software

_Accepted on 24 December 2026_

## Context

The first version is about gaze, emotions and voice ([requirement R4](../requirements.md)). A Raspberry Pi 5 decides, and an ESP32-S3 board in the head drives the eyes, the ears and touch ([circuit boards](../electronics.md)). No part has been bought yet, so everything must run without hardware.

## Decision

- **Python on the Raspberry Pi** (`software/brain`), standard library only at run time. One pure step function receives perceptions and returns the pose, the face and the voice.
- **C++ on the head board**, in a later change. It draws the eyes and moves the ears.
- **A simulator in a web page**, served by Python on this computer only, in plain JavaScript without a build step.
- **Translations in one JSON file per language**, read by Python and by the page alike.

## Consequences

- The whole behaviour is tested without hardware, network or real time.
- Two languages to maintain, and a serial protocol to define between them.
- JSON files have no plural rules. They will be reviewed if a text needs them.

## Rejected alternatives

- **MicroPython on the head board**: a single language, but probably less fluid eyes on two screens. Not measured.
- **All behaviour on the head board**: vision and voice need the Pi.
- **gettext**: compiled files and a tool to install, and a second mechanism for the page.
- **ROS 2**: too heavy for one head and one computer.
