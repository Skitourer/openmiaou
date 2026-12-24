# Design requirements of the cat robot

_Version of 23 December 2026_

Every new version of the robot must meet these requirements before it is presented as finished.

## The robot

| No. | Requirement |
| --- | --- |
| R1 | A companion for the home, for children and adults |
| R2 | Cat shape, with the approved proportions, everything scaled up to a height of **35 cm** |
| R3 | It rolls, sees with a camera, speaks and connects to Wi-Fi |
| R4 | Priorities of the first version: gaze, emotions, voice. Petting next. Later: mobile camera and return to base |
| R5 | The head turns left and right, and upwards to follow a person's gaze |
| R6 | It gets up by itself when it falls, including on its side, using its legs and tail. It meows if it cannot |
| R7 | It learns from its environment, with training on a digital twin for some tasks |
| R8 | Built in three steps: head alone on a stand, rolling base, complete body |
| R9 | Ambitious, but easy enough to make at home: parts printable on the Prusa MK3S (250 x 210 x 210 mm), simple soldering, circuit boards outsourced if needed |
| R10 | Nothing is ordered or printed before the stable version |

## Mechanics and shells

| No. | Requirement |
| --- | --- |
| M1 | An internal skeleton carries every component. The outer parts are only shells screwed onto it |
| M2 | No internal part moves when the robot rolls or falls |
| M3 | No gap without a shell near the wheels |
| M4 | Nested parts really fit into each other, with a planned clearance (0.3 mm for the tail) |
| M5 | No resting position in which the robot stays stuck: the tail acts as a rear support |
| M6 | Each component is drawn from its manufacturer's dimensions. An assumed dimension is marked as such |
| M7 | The distance sensor is integrated now, with its mount and its cable |
| M8 | Space is reserved for other sensors and an expansion board |
| M9 | Main switch and on/standby button on the back |

## Fastening, assembly and maintenance

| No. | Requirement |
| --- | --- |
| F1 | Every part is really fastened, and it is visible how. No part floats |
| F2 | Every screw goes through a real hole and bites into an insert, a nut or a pilot hole, in the drawings as in the video. All screws, inserts and nuts are in the 3D model, with their real length and real head, and do not interfere with any part |
| F3 | The tool fits: screwdriver, wrench and soldering iron have straight access over their full length |
| F4 | A brass insert goes in straight, in a flat face, at the right depth, and never sticks out towards the shell |
| F5 | A screw head sits flat, never on a sloped surface |
| F6 | First assembly is ergonomic, in a logical order checked step by step in 3D |
| F7 | Disassembly for maintenance is ergonomic: a shell or the battery comes out without undoing or unplugging everything |
| F8 | A keying feature on every critical part, so that it only fits the right way round |
| F9 | For each added part: plan its fastening, its cable and tool access straight away |
| F10 | A test plate to practise setting inserts, to be printed just before the final parts |

## Wiring, electronics and charging

| No. | Requirement |
| --- | --- |
| E1 | All cables are drawn, with their route, connector and tie, and slack at the joints |
| E2 | Each component is connected right after it is fitted, one after the other. Wiring is a real design requirement: routing the cables and plugging them in must be possible with adult fingers |
| E3 | Connectors remain accessible for maintenance, and the head unplugs at the neck |
| E4 | USB-C charging from the first version |
| E5 | Fixed charging station shaped like a food bowl, contacts on the chest, planned now and built later |
| E6 | Charging station safe by default, without relying on software, with no possible short circuit |
| E7 | Raspberry Pi 5 in the robot. A local home automation server or a computer may help |
| E8 | Accelerometer and gyroscope on the body board for balance and fall detection |
| E9 | A qualified person reviews the battery, the charging and the power board before manufacture and power-up |
| E10 | Circuit boards with 4 layers at most, as far as possible, to stay standard and limit the price |
| E11 | Operation and safety of the boards validated against the standards of the field, especially power, without weighing down a home-made project |

## Temperature and safety

The 35 approved safety requirements are in the [CE-style requirements list](safety-requirements.md). Those that weigh most on the design:

| No. | Requirement |
| --- | --- |
| S1 | 45 °C at most on any surface that can be touched, charging included |
| S2 | Fan kept, charging module on standoffs and away from the shell |
| S3 | Plastic, battery and Raspberry Pi stay below their temperature limits |
| S4 | 4 km/h at most |
| S5 | When the robot has fallen, the wheels may turn for a few seconds to help it get up, whatever its position. They are cut off if it is lifted or charging, and as soon as a wheel strains or stalls |
| S6 | Charging station harmless, even with spilled water |
| S7 | Fuse close to the battery, battery protection independent of the software |
| S8 | No possible finger trap around the wheels, legs, neck and tail |
| S9 | No images or sounds ever sent to the internet. A "guest" mode cuts camera and microphone |

## Checks to repeat for each version

1. Collisions between parts, at rest and over the full travel of the joints.
2. Assembly simulated step by step, cables included, then removal of the shells and the battery.
3. Each screw: hole, bite in the material, flat seat, length, tool access.
4. Each insert: flat face, sufficient depth, no protrusion.
5. Each cable: free route, routing and plugging possible with adult fingers at the planned step, tie, slack at the joints.
6. Balance, falls and getting up, simulated.
7. Temperatures recalculated if the shape, the power or the place of a component changes.
8. Size and print orientation on the MK3S.
9. Documents and models updated, outdated versions deleted, videos under 8 MB.
10. Written status: what is checked, what is assumed, what remains to be measured on the real parts.
