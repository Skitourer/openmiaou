# Head software

The brain of the head decides where the robot looks, which emotion it shows and what it says. It only runs in simulation for now: no real microphone, screen or servo is connected yet, and the only camera is the webcam of the computer.

![Head simulator](images/head-simulator.png)

## Try the simulator

[uv](https://docs.astral.sh/uv/) is the only tool to install. From the root of the repository:

```bash
cd software/brain
uv run openmiaou-simulator
```

Then open <http://127.0.0.1:8765>. The page is only reachable from this computer. The settings are environment variables, listed in `software/brain/.env.example`. To use a file: copy it to `.env`, then run `uv run --env-file .env openmiaou-simulator`.

The page plays the cat sounds and the phrases. French phrases are recorded with the robot's voice. In English, they are read by a voice installed on the computer, or only written if there is none.

With the webcam button, the robot looks at the person in front of the computer. The pictures go from the page to the program on the same computer, are used at once and are never written. Guest mode and sleep turn the webcam off, and only a new click starts it again.

To see the eyes really drawn by the head board, build its [preview](head-board.md) and set `OPENMIAOU_HEAD_PREVIEW`.

## How it works

```mermaid
flowchart LR
  IN[Perceptions<br/>person, noise, speech,<br/>petting, command] --> PRIV{Camera and<br/>microphone allowed?}
  PRIV -- no: touch and commands only --> MOOD
  PRIV -- yes --> MOOD[Mood<br/>pleasure, energy]
  MOOD --> FACE[Face<br/>lids, pupils, ears]
  MOOD --> GAZE[Gaze<br/>eyes, then neck]
  PRIV --> VOICE[Voice<br/>sounds, phrases]
```

Every step takes the perceptions and the elapsed time, and returns the full state of the head. With the same seed, the same inputs give the same behaviour.

| Module | Role |
| --- | --- |
| `limits` | Hard limits of joints, speeds, blinks and sound |
| `privacy` | Sleep and guest modes |
| `emotion` | Calm, happy, curious, surprised, scared, drowsy, asleep |
| `expression` | Eyelids, pupils, ears and blinks |
| `face_detector` | Finds the faces in a picture, with [YuNet](decisions/0004-face-detection.md) |
| `people` | From the faces to the one person to look at |
| `gaze` | The eyes jump first, then the neck follows |
| `voice`, `sounds` | What to say, and the computed meow, trill and purr |
| `speech` | Phrases recorded in advance |
| `head_link` | [Messages](head-protocol.md) exchanged with the head board |
| `simulator` | Web page and its local server |

## Who the robot looks at

- Someone new must be seen in two pictures in a row, in the same place.
- With several people, the robot starts with the one whose face looks largest, then stays with them.
- It changes when another face looks 1.5 times larger for 1 second.
- A face hidden for less than 1 second is still looked at.

The robot recognises nobody: it only knows where a face is, and how large it looks. By calculation, it sees a face up to about 7 m away. Faces in profile, in the dark or against the light still have to be tried with the real camera.

## Requirements covered in simulation

| No. | What the program does | What remains |
| --- | --- | --- |
| R5 | Neck kept within ±70° sideways, 40° up and 15° down, at 60°/s at most | Drive and test the real servos |
| S1 (sound) | Samples limited to half of full scale | Measure 80 dB(A) at 50 cm on the real loudspeaker |
| S2 | The eyes never close more than 3 times per second | Check on the real screens |
| D4 | No image, sound or text leaves the computer | Same rule for the future speech recognition |
| D5 | Orange dot in both eyes while the camera and the microphone may work, and a sleep command that cuts them, webcam included | Cut the real camera and microphone |
| D7 | The robot introduces itself as a robot the first time it sees someone | Wording for children to be reviewed |
| D8 | Guest mode: only touch and commands are used. Waking up does not end it | Cut the real camera and microphone |

Left alone, the robot gets drowsy but never sad, so that nobody feels guilty for walking away.

## Not done yet

- Serial connection with the [head board](head-board.md): only its messages exist.
- Real drivers: neck servos, camera, microphone, loudspeaker.
- Speech recognition and free speech: only the recorded phrases can be said.
- Recorded English phrases.
- Direction of the ears: the 3D model allows 30° one way and 80° the other. The program stays within ±30° until this is checked on real parts.

## Change a phrase

The phrases are recorded in advance with [Piper](https://github.com/OHF-Voice/piper1-gpl), so the robot needs neither Piper nor its voice model. After changing a text in `locales/fr.json`, download [the "siwis" voice, medium quality](https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium) (`.onnx` and `.onnx.json`) outside the repository, then, from `software/brain`:

```bash
uv run python scripts/record_phrases.py fr path/to/fr_FR-siwis-medium.onnx
```

A test fails as long as the recordings do not match the texts. Listen to them before committing.

## Checks

From `software/brain`, the same as in CI:

```bash
uv run ruff format --check .
uv run ruff check .
uv run pyright
uv run pytest
npm ci
npm run check
```
