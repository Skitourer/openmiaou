# ADR 0004: face detection

_Accepted on 24 December 2026_

## Context

The robot must look at people (requirement R4), on its own Raspberry Pi 5 and without sending any image to the internet (requirement D4).

## Decision

- **YuNet**, a face detection model of 0.2 MB (MIT), stored in the repository.
- **OpenCV** (Apache-2.0) to run it, with NumPy.
- Pictures of 640 × 360 pixels, about 10 times per second.
- **Detection only**: nobody is recognised, no picture is kept.
- The simulator can use the webcam, only after a click and only on the same computer.

## Consequences

- By calculation, about 30 ms per picture on the Pi 5, from the [OpenCV measurements](https://github.com/opencv/opencv_zoo/blob/master/benchmark/README.md) on the same type of processor. To be measured.
- OpenCV weighs 35 to 65 MB to download.
- The tests use drawn faces, never a photograph. They do not measure how well real faces are detected.

## Rejected alternatives

- **MediaPipe**: also free, but it installs OpenCV and other libraries that are not needed here.
- **ONNX Runtime alone**: a little lighter, but the reading of the model's results would have to be written.
- **AI camera or accelerator**: one more part to buy, unnecessary at this speed.
