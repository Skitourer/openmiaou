# Circuit boards of the cat robot

_Version of 23 December 2026_

The robot uses six boards, all with 4 layers at most: two for the body board, one for charging, one in the bowl, one in the head, one on the Raspberry Pi. They are drawn but not manufactured. **The Pi header board and the head board are enough for step 1. The charger board, the bowl board and the two halves of the body board are waiting for a review by a qualified person.**

## The six boards

| Board | Size | Copper | Role | Step |
| --- | --- | --- | --- | --- |
| Pi header board | L-shaped, on the Pi pins | 4 layers | Connects the Pi to the head, the body, the amplifier and the fan | 1 |
| Head board | 31.6 x 37 mm | 2 layers | Drives the eyes, the ears and touch, with a XIAO ESP32-S3 Plus | 1 |
| Body board, front | 82 x 31 mm | 4 layers | Receives all the body connectors, switches the power (battery, motors, wheels) and carries the resettable fuses | 2 and 3 |
| Body board, rear | 52.6 x 33 mm | 4 layers | Makes the 5 V, keeps the balance, with an RP2350-Zero and an LSM6DSO (accelerometer and gyroscope) | 2 and 3 |
| Charger board | 28 x 31 mm | 4 layers | Charges the 3S battery from USB-C or the dock, with a BQ25798 | 3 |
| Bowl board | 52 x 27 mm | 2 layers | Lets the 5 V through only if the robot is in place: sealed contacts closed by a magnet, TPS2552 switch limited to about 1.3 A | 3 |

The two halves of the body board are soldered at a right angle by a 2 x 18 pin header. The assembly slides into the grooves of the frame, above the battery.

## Energy flow

```mermaid
flowchart LR
  BAT[3S battery<br/>7.5 A fuse proposed] --> GEN[1. Main<br/>switch on the back]
  GEN --> CONV[Converter<br/>5 V, 5 A] --> PI[Raspberry Pi<br/>and head, collar, air]
  GEN --> MOVE[2. Movement<br/>off by default] --> SERVO[Servos<br/>neck, legs, tail]
  MOVE --> WHEELS[3. Wheels<br/>off by default] --> MOT[Wheel motors]
  USB[5 V charger<br/>USB-C or dock] --> CHG[Charger board<br/>BQ25798, to be reviewed] --> BAT
  USB -. blocks the wheels with a circuit, no software .-> WHEELS
```

The Raspberry Pi can stay on while the motors are off. The wheels have their own cut-off: the legs and the tail remain usable for getting up.

## Planned protections

These protections are drawn, not tested yet.

- **Motors off by default.** 4.7 kΩ pull-down resistors hold the commands at zero as long as the program is not running. This low value takes into account a known defect of the RP2350 inputs (version A2).
- **Wheels cut off separately.** The program cuts them if the robot is lifted. After a fall, it may turn them for a few seconds to get up, whatever its position: 0.25 N·m at most in the simulation, stop as soon as a wheel strains or stalls.
- **Wheels blocked while charging.** As soon as the charger is present, a transistor cuts the wheels without going through the program.
- **One resettable fuse per output**: tail, neck, legs, left wheel, right wheel, collar, head, fan, charging and expansion connector.
- **A fuse close to the battery.** Proposal: 7.5 A mini blade, at most 50 mm from the battery positive, on AWG 16 wire.
- **Battery protected by itself.** It must have its own protection circuit and a temperature probe.
- Charging stopped below 0 °C and above 45 °C. The battery probe, which must be a 10 kΩ 103AT type, drives the charger directly, without going through the program. From about 31 °C, charging stops 0.4 V earlier.
- **Materials.** Lead-free boards (ENIG finish). Battery frame and hatch in V-0 flame-retardant filament.

## Body board connectors

The different connector sizes act as keying. Three groups remain identical and need a label: the two motors, and the three servos among themselves.

| Connector | Type | Pin 1 to the last |
| --- | --- | --- |
| Battery | XT30 | ground, battery + |
| Tail, neck, legs (3 connectors) | Molex 5267, 3 pins | ground, power, servo bus |
| Left and right motors (2 connectors) | JST ZH 4 | RX, TX, ground, power |
| Distance sensor | JST PH 6 | 3.3 V, ground, SDA, SCL, unused, standby |
| Switch and button | JST PH 5 | switch, ground, button, ground, unused |
| 5 V charging input | JST PH 4 | USB 5 V, dock 5 V, ground, ground |
| Back touch | JST PH 2 | pad, ground |
| Light collar | JST PH 3 | 5 V, signal, ground |
| Battery probe | JST ZH 2 | probe, ground |
| Raspberry Pi (top of the rear board) | JST PH 10 | ground, shutdown, TX, RX, ground x 3, 5 V x 3 |
| Charger board (top of the rear board) | JST PH 6 | USB 5 V, dock 5 V, ground x 2, probe, battery + |

## Pi header board and head board connectors

| Board | Connector | Type | Pin 1 to the last |
| --- | --- | --- | --- |
| Pi header | Raspberry Pi | 2 x 20 socket, underneath | Pi pins |
| Pi header | Body board | JST PH 10 | ground, shutdown, TX, RX, ground x 3, 5 V x 3 |
| Pi header | Head | JST PH 4 | 5 V, ground, TX, RX |
| Pi header | DFR0954 amplifier | 5 soldered wires | 5 V, ground, BCLK, LRC, DIN |
| Pi header | Fan | JST PH 2 | 5 V, switched return |
| Pi header | Expansion board (V2) | JST SH 4 | ground, 3.3 V (0.2 A resettable fuse), SDA, SCL |
| Head | Left and right screens | 8 soldered wires each | 3.3 V, ground, MOSI, SCK, CS, DC, RST, backlight |
| Head | Left and right ears | 3-pin header | signal, 5 V, ground |
| Head | Link to the Pi | JST PH 4 | 5 V, ground, TX, RX |
| Head | Head touch | JST PH 2, lying flat | pad, ground |

The fan runs by default as soon as the Pi is powered. The Pi can then set its speed through pin 11 (GPIO17).

## Temperature

With the shell closed, the Raspberry Pi gets too hot: a 30 x 30 x 10 mm fan is therefore added. Calculated values, room at 25 °C, normal use at 10 W, fan on the right:

| Element | Closed shell | With fan | Target limit |
| --- | --- | --- | --- |
| Raspberry Pi chip | 82 °C | 58 °C | [80 °C](https://www.raspberrypi.com/news/heating-and-cooling-raspberry-pi-5/) |
| Battery | 42 °C | 34 °C | 45 °C while charging (example cell) |
| Internal plastic | 57 °C | 45 °C | [68 °C](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2023/10/c34f5f47-tds_prusament-petg_n_de.pdf) |
| Shell surface | 47 °C | 38 °C | 45 °C |

**Intense use.** At 17.5 W continuous, ventilated, one point of the shell would reach 46 °C, 1 °C too much. The program will therefore have to limit the duration of intense efforts.

**Slow charging.** The input is limited to about 1 A at 5 V, or 0.6 W of estimated losses: 38 °C at most on the shell with the robot off, 39 °C with the robot on and ventilated. With 1.5 W of losses, one point would reach 55 °C. So do not replace resistors R2 and R3, which set this limit.

These figures are estimates: part of the power values is assumed, the head is not calculated, nothing is measured.

## To be reviewed before any order

A person qualified in power electronics and lithium batteries must validate these points. **Do not order the body board before that.**

- [ ] Choice of the 3S battery, its protection circuit and its probe
- [ ] Schematic of the BQ25798 charger board: 3S 12.6 V setting, input limited to about 1 A, probe thresholds
- [ ] Footprint of the BQ25798 (RQM0029A, KiCad library) to be compared with TI's dimensioned drawing
- [ ] Battery fuse: rating, fuse holder, wire gauge
- [ ] AON6407 power transistors: heating and inrush current at start-up
- [ ] Behaviour when the motors brake and send current back
- [ ] Complete schematic of the two halves of the body board

Bowl board, set aside for now and also to be reviewed when the time comes: it must stay at 0 V without the robot, even when wet. It is to be varnished, and tested with water before any use.

## Manufacture and check

1. Measure the real components: screens, connectors, XIAO and RP2350-Zero modules. Their dimensions come from the manufacturers' drawings.
2. Order the Pi header board and the head board first, with their components assembled if possible. Everything then holds with a few wire solder joints.
3. Before connecting the Pi, check with a multimeter that there is no short circuit between 5 V and ground.
4. First test on a current-limited laboratory power supply, without the Pi.
5. For the body board, wait for the review, then do the first test without battery and without motors, with that same person.

The files are in `hardware/electronics`: KiCad sources, PDF schematic, component positions and two images per board, plus `components.csv` for the whole set. The manufacturing files (Gerber) are not published until the review is done.

Checks already done by software: no missing connection or clearance fault, identical connections between schematic and board, 418 successful electrical checks, currents and voltage drops calculated. They replace neither the review nor the tests.
