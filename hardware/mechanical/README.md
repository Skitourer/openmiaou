# 3D model

- `robot/`: complete robot, 35 cm tall.
- `head-stand/`: head on a desk stand, the first build step.

| File | What |
| --- | --- |
| `*.step` | Assembly for any CAD program. Head shell, neck, legs, tail and cables are meshes and are **missing** from it |
| `print/*.3mf` | All printed parts laid out by plate, PETG or TPU, bed of 250 x 210 mm |
| `source/*.txt` | Parametric sources (Partdown, French comments), including the parts missing from the STEP file. `main.asm.txt` is the assembly |

Nothing has been printed yet: clearances, inserts and joints are untested. Have someone
qualified check the design before using any part.
