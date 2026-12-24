# ADR 0003: tools and messages of the head board

_Accepted on 24 December 2026_

## Context

The head board drives two screens, two ears and a touch pad in C++ ([ADR 0001](0001-head-software-architecture.md)). Its program must be testable before the board exists, and stay safe if the Raspberry Pi stops answering.

## Decision

- **ESP-IDF 6.0.3**, the official Espressif framework, and its official GC9A01 screen driver (Apache-2.0).
- **Logic apart from the hardware**, in `head_core`, compiled as is on a computer and tested with GoogleTest.
- **Binary messages** with a checksum, encoded with COBS ([description](../head-protocol.md)).
- **Eyes drawn line by line**, without storing a full picture.

## Consequences

- The simulator can show the eyes drawn by the real code.
- Messages are written twice, in Python and in C++. Shared examples detect a difference.
- ESP-IDF is heavy to install: about 2 GB to download. It is only needed to program the board.

## Rejected alternatives

- **Arduino**: simpler to start with, but harder to test automatically.
- **Text messages (JSON)**: readable, but longer, and without error detection.
- **LVGL**: a complete interface library, oversized for two eyes.
