# Test plan of the circuit boards

_Version of 23 December 2026_

**A board moves to the next step only if all its tests have passed.** The order goes from the least to the most risky: board alone, then limited power supply, motors, and finally battery. The expected values assume the boards corrected according to the [validation of 23 December](board-validation.md).

## Rules

- Write the value read in the "Reading" column, even if the test passed.
- Cut the power immediately in case of smell, smoke, a component burning to the touch, or a current that reaches the set limit.
- After a repair, repeat all the tests of that board from the unpowered check.
- Set the current limit before connecting. Always connect and disconnect with the power off.
- Keep children and animals out of the room during motor and battery tests.

## Equipment

| Equipment | What for |
| --- | --- |
| Multimeter with continuity beep and maximum hold | Almost all the tests |
| Adjustable power supply 0 to 15 V, 5 A, current-limited | Replacing the battery |
| Power resistors: 1 Ω 50 W, 2.7 Ω 100 W, 4.7 Ω 50 W, on metal | Loads and fuse tests |
| 1 kΩ resistors | Discharging the switched-off outputs to read 0 V properly |
| Infrared thermometer or probe | Heating |
| Magnifier | Solder joints |
| Entry-level oscilloscope, optional | Start-up peaks |
| Fire extinguisher or bucket of sand, surface that does not burn | Battery and charging |

The power resistors become burning hot: 30 seconds at most per fuse test.

## A. Before ordering

A1 to A4 are done by software on the corrected files. A5 to A7 need a person.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| A1 | Automatic check of the four schematics | 0 discrepancy |  |
| A2 | Layout check with the AISLER rules, 4 layers at most | 0 clearance, drill or connection fault |  |
| A3 | Current in the power copper, and simulations of start-up and pushed wheels | Peak below 10 A, less than 12.6 V on the servos |  |
| A4 | Manufacturing files reviewed: outlines, drills, layers, component orientation | Identical to the drawn board |  |
| A5 | 1:1 paper printout, real modules and connectors placed on it | All the pins line up |  |
| A6 | Manufacturer's preview: pin 1, orientation of diodes and capacitors | Matches the board images |  |
| A7 | Review of battery, charging and power by a qualified person | Written approval, remarks handled |  |

## B. On receipt, unpowered

To be done on each board, with nothing connected.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| B1 | Magnifier: solder joints (reference IPC-A-610, class 2), bridges, crooked components | No defect |  |
| B2 | Orientation of diodes, transistors, polarised capacitors and modules | Matches the schematic |  |
| B3 | Resistance between ground and each supply: 5 V, 3.3 V, battery, V\_SW, V\_MOT, V\_RM | No beep; more than 100 Ω once the value is stable |  |
| B4 | Resistance between neighbouring supplies: battery and 5 V, 5 V and 3.3 V, V\_MOT and V\_RM | No beep |  |
| B5 | Continuity of the 36 pins between the two halves of the body board, and with their neighbours | Beep on the right pin, none between neighbours, unless same net |  |
| B6 | Each cable, pin by pin, with a light pull on each wire | 1 to 1, 2 to 2, etc.; no wire comes out |  |
| B7 | Each connector presented backwards and on the neighbouring connectors | Does not fit, or carries a label |  |

## C. Pi header board

C1 to C4 are done without the Pi. The power supply connects to the connector towards the body board: pins 8, 9 and 10 to the positive, pins 5, 6 and 7 to ground.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| C1 | 5.0 V, 0.1 A limit, nothing else connected | Less than 5 mA |  |
| C2 | Voltage on pins 2 and 4 of the Pi, the head connector, the amplifier and the fan | 4.9 to 5.0 V everywhere |  |
| C3 | Voltage on the Pi signal pins: 8, 10, 7, 29, 12, 35, 40, 37 | Less than 0.1 V, never 5 V |  |
| C4 | 1 Ω on the head output, 5 A limit, 30 s at most | The fuse trips, then resets after cooling |  |
| C5 | Pi fitted, 3 A limit, without head or amplifier | The Pi starts, at least 4.8 V on its pins |  |
| C6 | Fan, from power-up, before any program | It runs, with at least 4.5 V across it |  |
| C7 | Fan speed commanded at 0, 50 and 100% | Stop, medium, full speed |  |
| C8 | Amplifier: low sound, high sound, then voice at normal volume | Clean sound, the Pi does not restart |  |

## D. Head board

D1 to D3 are done with the power supply alone. The others use the Pi header board and the Pi.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| D1 | 5.0 V, 0.5 A limit, without screens or ears | Less than 0.2 A |  |
| D2 | 3.3 V voltage at the screen connectors | 3.2 to 3.4 V |  |
| D3 | XIAO USB on a computer, power supply disconnected | Less than 0.5 V on the 5 V line of the board |  |
| D4 | One screen, then both: red, green, blue, different image left and right | Right colours, sides not swapped |  |
| D5 | Brightness at 0, 50 and 100% | Three distinct levels |  |
| D6 | One ear, then both, full travel for one minute | Smooth movement, 5 V above 4.7 V, no restart |  |
| D7 | 50 strokes of the head, then 5 minutes without touching | At least 48 detected, no false detection |  |
| D8 | Link with the Pi: 10,000 messages in each direction, ears moving | No lost or wrong message |  |
| D9 | Neck cable bent over its full travel, 100 times, during D8 | No interruption |  |

## E. Body board, power supply

The two halves are assembled, without Pi, motors, servos or battery. The power supply, set to 12.0 V, replaces the battery on the XT30 connector. Place a 1 kΩ resistor between ground and V\_MOT, and another between ground and the positive of a wheel connector.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| E1 | Polarity checked, 0.1 A limit, switch open | Less than 0.1 mA; V\_SW close to 0 V |  |
| E2 | Switch closed, without touching the button | V\_SW at 12 V, 5 V at 0 V, less than 2 mA |  |
| E3 | 0.5 A limit, button held | 4.8 to 5.2 V on the 5 V, 3.2 to 3.4 V on the 3.3 V |  |
| E4 | Button released, RP2350 without a program (started with BOOT pressed) | The 5 V drops |  |
| E5 | Same state as E4, button held: V\_MOT and wheel connectors | 0 V |  |
| E6 | Test program loaded, button pressed then released | The 5 V stays present |  |
| E7 | 5 V load: 2.7 Ω and 4.7 Ω in parallel (3 A), 2 A limit, 10 minutes | At least 4.9 V, 5 V module below 85 °C |  |
| E8 | E7 repeated at 9.0 V, 2.5 A limit | At least 4.9 V, no cut-off |  |
| E9 | Voltages read by the RP2350 at 9.0, 11.0 and 12.6 V | Within 0.2 V of the multimeter |  |

## F. Body board, functions

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| F1 | MOVE enabled then disabled | V\_MOT at 12 V, then 0 V |  |
| F2 | ROUES (wheels) enabled with MOVE, then disabled | Wheel connectors at 12 V, then 0 V |  |
| F3 | ROUES disabled, MOVE enabled | 12 V at the servos, 0 V at the wheels |  |
| F4 | Accelerometer, board resting on its six faces | 1 g on the right axis, within 0.1 g |  |
| F5 | Distance sensor facing a wall at 20, 50 and 100 cm | Within 5 cm |  |
| F6 | Back stroke, 50 times, then 5 minutes without touching | At least 48 detected, no false detection |  |
| F7 | Collar: red, green, blue, dim white | Right colours, no flicker |  |
| F8 | One servo at a time, connected to each connector | It responds and moves smoothly |  |
| F9 | Link with the Pi: 10,000 messages in each direction | No lost or wrong message |  |
| F10 | Shutdown requested with the button, with the Pi | The Pi shuts down cleanly, then the 5 V is cut |  |

## G. Body board, provoked faults

These tests check that the board makes itself safe on its own. Wheels and servos disconnected.

| No. | Provoked fault | Expected | Reading |
| --- | --- | --- | --- |
| G1 | RP2350 restarted ten times with MOVE and ROUES active | V\_MOT and wheels at 0 V until the program's command |  |
| G2 | Program deliberately frozen, motors active | Motors off in less than one second |  |
| G3 | Pi cable unplugged, motors active | Motors off in less than one second |  |
| G4 | 5 V on the charging connector, ROUES still enabled | Wheels at 0 V, without any action by the program |  |
| G5 | 2.7 Ω on each servo and wheel output, 5 A limit, 30 s at most. For the wheels, connect to the fuse output: the small connector does not withstand this current | The fuse trips, the other outputs are powered after the trip, then reset |  |
| G6 | 2.7 Ω on the collar output, then 4.7 Ω on the charging module output, 30 s at most | The fuse trips, then resets |  |
| G7 | Power supply moved to a wheel connector: 15 V, 50 mA limit, switch open | V\_MOT below 1 V: nothing flows back to the servos |  |
| G8 | RP2350 USB on a computer, power supply disconnected | Less than 0.5 V on the 5 V line |  |
| G9 | Voltage slowly lowered from 12.6 to 9.0 V | Alert, then clean shutdown at the chosen threshold |  |
| G10 | Switch open, motors active | V\_MOT at 0 V in less than 0.1 s |  |
| G11 | A servo unplugged in mid-movement, then plugged back in with the power off | Error reported, the other servos respond |  |
| G12 | 5.0 V, 0.1 A limit, on pins 8 to 10 of the Pi connector, main power supply disconnected | Less than 0.5 V at the 5V test point: nothing flows back to the module |  |
| G13 | ROUES disabled, motors connected, robot on blocks: voltage at the V\_RM test point | Less than 0.5 V: the serial link does not power the motors |  |

## H. With the motors, on the power supply

Robot on blocks, wheels in the air, except H5 to H7. The power supply is limited to 5 A.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| H1 | Connector of each wheel, before connecting | Positive on the red wire, ground on the black |  |
| H2 | One wheel, then both, slow speed | Right side, right direction, response to each command |  |
| H3 | Start-up peak of MOVE then of ROUES, on the oscilloscope | Less than 10 A; without an oscilloscope, the power supply does not drop out |  |
| H4 | One wheel blocked by hand with a glove | Stop by the program, no burning component |  |
| H5 | Robot pushed by hand, first slowly then fast, off then on | Maximum of V\_MOT below 12.6 V |  |
| H6 | Robot lifted, wheels running | Wheels cut off |  |
| H7 | Ten recoveries in a row | No fuse trips, note the maximum current |  |
| H8 | 9.0 then 11.0 V, wheels and servos running | Everything responds, note the voltage at which the wheels stop |  |

## I. Endurance, closed shell

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| I1 | Two hours of normal use, room at 25 °C | Components at 85 °C at most, shell at 45 °C at most |  |
| I2 | Ten minutes of intense use, right after I1 | Same limits, no restart |  |
| I3 | Fan unplugged, Pi under load | Alert or slowdown, shell at 45 °C at most |  |
| I4 | One hundred starts and stops | No failure |  |

## J. Battery and charging

**To be done with the qualified person, once the battery is chosen and the charger board received.** The robot stays under supervision, on a surface that does not burn.

| No. | Test | Expected | Reading |
| --- | --- | --- | --- |
| J1 | Battery alone: voltage, polarity, condition of the case and wires | 9 to 12.6 V, positive on the right pin |  |
| J2 | 7.5 A fuse at most 50 mm from the battery positive | Present and of the right rating |  |
| J3 | First start on battery, then H2 and H7 | Same results as on the power supply |  |
| J4 | Full charge, robot off, temperature noted every 15 minutes | Shell and battery at 45 °C at most, stop at 12.6 V at most |  |
| J5 | Charging, robot on | Wheels cut off, charging completes |  |
| J6 | Battery probe unplugged during charging | Charging stops |  |
| J7 | USB-C connected: voltage on the dock contacts | 0 V |  |
| J8 | Use until automatic shutdown | Clean shutdown before the battery cuts off, note the battery life |  |
| J9 | Robot stored with the switch open, one week | Less than 0.1 V of drop |  |
| J10 | Probe replaced by a resistor during charging: 33 kΩ (cold), then 3.9 kΩ (hot) | Charging stops in both cases, and resumes with 10 kΩ |  |
| J11 | Current drawn from the 5 V charger, battery at low charge | Between 0.8 and 1.0 A |  |
| J12 | 5 V on the dock input alone: voltage on the USB-C input | Less than 0.5 V |  |

## Final decision

The robot may be used by the family when all the tests from B to J have passed and the qualified person has given their approval. A single failure in parts G, H, I or J is enough to keep it out of use.

Repeat the parts concerned after any change of board, battery, charger or motor program.

## To complete

- Test programs of the RP2350, the head board and the Pi: not written yet. Parts C to J need them.
- Battery alert and shutdown threshold: to be set with the chosen model.
- Dock tests, including spilled water: to be added when its circuit is drawn.
- Thresholds for messages, strokes and delays: these are proposals, to be adjusted after the first tests.
