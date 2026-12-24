# Status of the 35 cm version

_Version of 23 December 2026_

Out of 49 requirements, 31 are met in the design files, 9 remain to be tested on real parts, 8 remain to be written, chosen or reviewed, and 1 is not met yet (heat under intense effort).

Everything comes from calculations and simulations: nothing has been measured on a real robot. A qualified person must review the battery, the charging and the power boards before manufacture and power-up.

## Not met yet

| No. | Finding | Next step |
| --- | --- | --- |
| S1 | Shell at 38 °C in normal use and 39 °C while charging, but 46 °C under continuous intense effort, for a limit of 45 °C | Limit the duration of intense efforts in software, then measure |

## To be written, chosen or reviewed

| No. | What exists | What is missing |
| --- | --- | --- |
| R7 | Learning ideas and reusable models listed | The training digital twin and the programs |
| F10 | Principle of the insert test plate | Drawing it at the end, just before the final parts |
| E9 | Review file ready | The review by a qualified person |
| E11 | 418 electrical checks passed, schematic and board compared pin by pin | The review, then tests on the real boards |
| S4 | Ceiling of 4 km/h set | The setting in software |
| S5 | Wheels cut off by the board when the charger is connected | Lift and stall detection, in software |
| S7 | 7.5 A fuse proposed close to the battery | The battery model with its protection, and validation of the fuse |
| S9 | "Guest" and sleep modes in the [head software](head-software.md), in simulation | Cutting the real camera and microphone |

## To be tested on the real parts

| No. | Calculated result | Test |
| --- | --- | --- |
| R1 | Size, voice and gaze designed for children and adults | Use at home |
| R6, M5 | 96 lying starts out of 96 recovered, on wood and on carpet: about 4 s on average, 13 s at worst, with a tail 9 cm longer | Repeat the falls on the real robot. The call-for-help meow remains to be programmed |
| M2 | Each internal part is screwed or wedged in the model | Vibrations and falls, first with a dummy battery |
| M6 | Parts drawn from their manufacturers when the dimension exists | Measure servos, motor version, loudspeaker, sensor, connectors, switch and button |
| E6, S6 | Bowl drawn, then set aside: to be resumed later, the contacts stay on the robot. A magnet enclosed in the robot enables charging: 0 V without the robot, even when wet and even with a single fault. Pierced bottom, arm closed at the top | Review of the board, then tests with water. 5 V remain possible if a magnet and a lot of water are combined, or if water arrives during charging |
| S3 | In normal use: Pi chip 58 °C, battery 34 °C, plastic 45 °C. Closed shell without fan: 82, 42 and 57 °C. Intense effort with a failed fan: about 104, 47 and 67 °C, so the Pi must slow down | Measure with probes, and stop intense efforts if the fan no longer turns |
| S8 | 4.3 mm between leg and wheel. Entries of 5 to 12 mm remain near the wheels | 5 and 12 mm rods on all joints, motors at reduced force |

## Met in the design files

| No. | What was checked |
| --- | --- |
| R2 | 35 cm high, everything scaled up, same proportions |
| R3, R4, R5 | Wheels, camera, voice, Wi-Fi and moving head in place; gaze, face detection and cat sounds [in simulation](head-software.md), the rest of the software remains to be written |
| R8, R9, R10 | Three steps kept, parts sized for the MK3S, nothing ordered or printed |
| M1, M3, M4 | Load-bearing skeleton, side cheeks near the wheels, planned fit clearances |
| M7, M8, M9 | Distance sensor mounted, spaces reserved, buttons on the back. The expansion board mount is drawn, to be checked with the real board |
| F1 to F9 | 267 assembly steps simulated with full tools, then repeated with all screws in place; 179 screws, inserts and nuts in the 3D model, checked one by one, shells and battery removable |
| E1, E2 | Cables drawn, and connectors checked with adult fingers. The Pi and charger board cables plug into the body board before it is fitted |
| E3 | Front connectors accessible with the chest open, and head unpluggable at the neck. For the two rear connectors, the body board must be taken out |
| E4, E5 | USB-C charging drawn, bowl contacts planned on the chest |
| E7, E8 | Pi 5 in place, accelerometer and gyroscope on the body board |
| E10 | 6 boards: four with 4 layers, two with 2 layers |
| S2 | Fan kept, charger board on standoffs, away from the shell |
