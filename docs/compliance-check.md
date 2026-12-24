# Cat robot: compliance check

_Version of 23 December 2026_

The robot is not compliant yet: 1 requirement needs a correction (heat), 1 has a solution that was drawn then set aside, to be tested with water later (bowl), and 9 need a choice or a setting to be specified. The separate wheel cut-off is now in the board design files. The charger board is drawn; neither it nor the body board should be ordered before review by a qualified person.

This check covers the design files: 3D model, board schematics, wiring plan and assembly guide. Nothing has been measured on a real robot. It follows the [list of the 35 approved requirements](safety-requirements.md).

| Verdict | Number | Requirements |
| --- | --- | --- |
| To correct | 1 | F1 |
| To complete | 9 | M4, M6, E3, E4, E5, E8, E9, F2, C3 |
| To measure or test | 7 | M1, M2, M3, M5, E7, E10, S1 |
| To write (software, instructions) | 9 | S2, D2 to D8, N1 |
| Compliant in the design files | 9 | M7, E1, E2, E6, E11, F3, F4, S3, D1 |

## To correct

| No. | Finding | Proposed correction |
| --- | --- | --- |
| F1 | Simulation of the 35 cm robot, room at 25 °C: 38 °C on the shell in normal ventilated use, 39 °C while charging. In continuous intense use (17.5 W), one point reaches 46 °C. The limit is 45 °C | Limit the duration of intense efforts in software, then measure. Charging is limited to about 1 A by the board itself: with 1.5 W of losses instead of 0.6 W, one point would reach 55 °C |

## To complete

| No. | Finding | To do |
| --- | --- | --- |
| M4 | The servos protect themselves against overload, but [their maximum torque is set to 100% by default](https://docs.waveshare.com/Memory_Map_Explanation/ST_Servo_Memory_Map_Explanation). The wheel motors only cut off [after 5 s of stalling](https://waveshare.com/wiki/DDSM210) | Set the torque to the simulated level (0.8 N·m for the legs, 1.5 N·m for the tail), then measure the force on a dummy finger |
| M6 | The wheels now have their own transistor, off by default. They may turn for a few seconds to get the robot up, whatever its position. In simulation at 35 cm: 5 s at most per attempt, 0.25 N·m at most, stop within 0.15 s if a wheel stalls. The motor has no torque command | Write in software the 4 km/h limit, the cut-off if the robot is lifted, the duration of the recovery and the stop on a stalled wheel. Measure the force on the real motor |
| E3 | 3S battery planned, but no model chosen | Choose a model with proof of EN 62133-2 |
| E4 | Protection circuit planned in the battery. The probe stops charging below 0 °C and above 45 °C (by calculation), but does not monitor discharge | Check that the protection also covers overheating during discharge |
| E5 | Proposal: 7.5 A mini blade fuse, at most 50 mm from the battery + | Have the rating validated by a qualified person and add it to the shopping list |
| E8 | Motors off by default, resistors R5 and R8 changed to 4.7 kΩ. The watchdog is written for the [head board](head-board.md), never tried on it, and missing for the body | Test it on the head, write it for the body |
| E9 | Connectors impossible to plug in backwards, but the two motor connectors are identical, as are the three servo connectors | Mark the cables by colour and check at start-up that each wheel is on the right side |
| F2 | Battery frame and hatch planned in V-0 flame-retardant filament | Choose the filament, for example [Prusament PETG V0](https://help.prusa3d.com/article/petg-v0_1050343). The page consulted does not mention the MK3S: to be checked before buying |
| C3 | Boards planned lead-free | Specify it when ordering, finish included |

## To measure or test

| No. | What is known | Test |
| --- | --- | --- |
| M1 | Soft ears and rounded shapes | Touch check of the printed parts, then after a fall |
| M2 | In the 35 cm model: 4.3 mm between leg and wheel, below the 5 mm limit, and 16.5 mm between head and collar. Bevelled entries of 5 to 12 mm remain near the wheels | Neck, tail, hip and legs to be tested in motion with 5 and 12 mm rods, motors at reduced force |
| M3 | Solid wheel, about 3 mm between the wheel and the side | Test with a dummy lock of hair |
| M5 | Battery enclosed in a screwed frame | Falls and shocks, first with a dummy battery |
| E7 | One 2 A resettable protection per motor branch | Stalled motor, with temperature measurement |
| E10 | Bowl drawn, set aside and to be resumed later: a magnet in the robot must close sealed contacts. By calculation, 0 V without the robot, even when wet and even with a single fault. With a magnet very close and a lot of water, 5 V remain possible, limited to about 1.3 A | Review of the board, then voltage measurement with water, robot absent then in place |
| S1 | No known sound level | Sound level meter at 50 cm, then limit in software |

## To write

S2 and D2 to D8 are the specification of the software. The [head software](head-software.md) and the [head board program](head-board.md) cover part of them, in simulation only. For D4, the software will have to block any sending of images or sounds outside the home, except in an alarm mode turned on deliberately. The light collar can serve as the indicator for D5. The N1 instructions, with their children's version, will be written once the battery and the dock are settled.

## Compliant in the design files

| No. | Why |
| --- | --- |
| M7 | Two magnets, both enclosed: the loudspeaker's behind the grille, and the bowl's (6 x 12 mm), glued in the connector holder behind the screwed chest |
| E1 | 3S battery: about 12.6 V at most |
| E2 | Commercial USB-C charger, no 230 V in the robot or in the dock |
| E6 | Hatch closed by 2 screws, battery on a connector |
| E11 | A transistor cuts the wheels as soon as the charger is connected, without going through the software. Checked in the files of the front board; to be tested on the real board |
| F3 | No textile or fur; the 0.5 mm foam under the battery remains to be chosen, not easily flammable |
| F4 | Structural parts consulted are in PETG; to be confirmed with the thermal simulation |
| S3 | [Class 1 sensor](https://cdn.sparkfun.com/assets/6/e/3/0/6/vl53l5cx-datasheet.pdf) behind a simple opening, without a lens |
| D1 | Radio of the Pi 5 and of the head board, without an amplifier; certificates to be attached |

## Speed of 4 km/h

With 140 mm wheels, 4 km/h corresponds to 152 revolutions per minute. [The motor peaks at 210 unloaded and its rated speed is 98](https://waveshare.com/wiki/DDSM210), or about 2.6 km/h. Near 4 km/h, it will have little force left to keep its balance. The real usable speed will therefore have to be found on the rolling base, with 4 km/h as the ceiling.
