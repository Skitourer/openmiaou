# OpenMiaou

[Français](README.fr.md)

A DIY cat-shaped home companion robot, 35 cm tall: it is meant to roll on two wheels, look
at you, show emotions and talk. Printable at home, with custom circuit boards.

![OpenMiaou 3D model](hardware/mechanical/robot/preview.png)

> **Not built in real life yet. Feel free to try, carefully!** Nobody has built this robot so
> far: every result comes from calculations and simulations, so expect to measure, adjust and
> fix things. You are encouraged to try building it and to share what you learn in the issues.
> The [head on its desk stand](hardware/mechanical/head-stand) is the best place to start: it
> has no battery.
>
> **Take special care with the battery.** The lithium battery, the charger and the power
> boards have **not yet been reviewed by a qualified person**. Do not order or power these
> boards before such a review. This is not a certified toy and must not be given to children
> in its current state.

## Status

| Area | State |
| --- | --- |
| 3D model | Complete at 35 cm, checked by simulation, nothing printed |
| Circuit boards | Six boards drawn, qualified review pending, nothing manufactured |
| Software | [Head software](docs/head-software.md) and [head board program](docs/head-board.md) running in simulation: gaze, emotions, voice, privacy modes. Nothing runs on real hardware yet |

## Contents

| Folder | What |
| --- | --- |
| [hardware/mechanical](hardware/mechanical) | 3D model of the robot and of its head on a desk stand |
| [hardware/electronics](hardware/electronics) | KiCad files, schematics, component list and checks |
| [docs](docs) | Requirements, safety, wiring, assembly, tests and parts list |
| [software/brain](software/brain) | Brain of the robot and its simulator |
| [software/head-board](software/head-board) | Program of the head board: eyes, ears and touch |
| [tools](tools) | Scripts behind the mechanical checks, thermal estimates and assembly videos |

Start with the [requirements](docs/requirements.md) and the
[design status](docs/design-status.md).

## Licences

- Code (`software`, `scripts`, `tools`, and the scripts in `hardware/electronics/generators` and
  `hardware/electronics/validation`): [MIT](LICENSE)
- Boards and 3D parts (rest of `hardware`): [CERN-OHL-P-2.0](hardware/LICENSE)
- Documentation (`docs` and the Markdown files): [CC BY 4.0](docs/LICENSE)

Copyright 2026 Skitourer. Everything is provided without warranty.

## Credits

Developed with the help of Claude. Third-party material is listed in [NOTICE.md](NOTICE.md).
