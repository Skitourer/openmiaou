# Head board program

The head board (XIAO ESP32-S3 Plus) shows the face decided by the Raspberry Pi and reports petting. **It has never run on a real board**: it builds for the ESP32-S3, and its logic is tested on a computer.

## What it does

- Draws both eyes on the round screens, about 20 pictures per second by calculation.
- Turns the ears.
- Reads the touch pad and tells the Pi when the head is petted.
- Talks to the Pi through [short checked messages](head-protocol.md). Wi-Fi and Bluetooth are not used.

## Safe by default

These barriers work even if the Pi misbehaves. None has been tested on the real board.

| Situation | Reaction |
| --- | --- |
| No valid message for 0.5 s | Ears released, calm eyes looking ahead, orange dot on: the head no longer knows whether the camera and the microphone work (requirements E8 and D5) |
| Angle outside the limits | Brought back to ±30° for the ears, and slowed down to 240°/s |
| Eyes asked to flash | Never more than 3 closings per second (requirement S2) |
| Program blocked for 2 s | Automatic restart, ears released |

## Folders

| Folder of `software/head-board` | Content |
| --- | --- |
| `components/head_core` | Messages, limits, eye drawing and touch detection, without anything specific to the board |
| `main` | Screens, servos, touch pad and serial port, with ESP-IDF |
| `host` | Tests and preview on a computer |

## See the eyes in the simulator

A C++ compiler and CMake 3.25 or later are needed. From `software/head-board/host`:

```bash
cmake --preset release
cmake --build --preset release --target head_preview
```

Then set `OPENMIAOU_HEAD_PREVIEW` to the path of the `head_preview` program and start the [simulator](head-software.md). With Visual Studio, the program is in `build/release/Release`. This has not been tried on Windows.

## Build and install on the board

With [ESP-IDF 6.0.3](https://docs.espressif.com/projects/esp-idf/en/v6.0.3/esp32s3/get-started/index.html), from `software/head-board`:

```bash
idf.py build
idf.py flash monitor
```

Disconnect the head cable before plugging in the USB cable, and follow part D of the [board tests](board-tests.md).

## To check on the real board

- Colours, orientation and sides of the screens, then a faster picture rate if the wires allow it.
- Direction, centre and travel of the ears.
- Touch threshold: 48 strokes detected out of 50, no false detection in 5 minutes.
- Brightness of the screens.
- 10,000 messages without error while the ears move.

## Checks

From `software/head-board/host`, as in CI on Linux:

```bash
cmake --workflow --preset sanitizers
clang-tidy -p build/sanitizers ../components/head_core/src/*.cpp preview.cpp tests/*.cpp
```
