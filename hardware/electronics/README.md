# Circuit boards

> **Do not order `body-front`, `body-rear`, `charger` or `dock` yet.** They carry the battery,
> charging and motor power, and wait for a review by a qualified person. That is why no
> manufacturing (Gerber) files are published.

| Folder | Board | Layers |
| --- | --- | --- |
| `pi-header` | Header on the Raspberry Pi | 4 |
| `head` | Eyes, ears and touch | 2 |
| `body-front` | Body connectors, power switching, fuses | 4 |
| `body-rear` | 5 V supply, balance | 4 |
| `charger` | 3S battery charger (BQ25798) | 4 |
| `dock` | Charging dock, on hold | 2 |

Each folder holds the KiCad 7 files, a PDF schematic, component positions and two images.
`components.csv` lists the components of all boards.

`generators/` holds the scripts that draw the boards. `validation/` holds the checks:

- `python3 erc.py <folder of .kicad_sch>`: connections, pinouts, cables, protections.
- `python3 drc_aisler.py <folder of .kicad_pcb>`: AISLER 4-layer rules.
- `python3 courant_continu.py <folder of .kicad_pcb> a1 a2 …`: voltage drops and current density.
- `ngspice -b <file>.cir`, from its folder: start-up and pushed wheels.
- `python3 gamelle.py`: dock voltage with water, magnet and single faults.
