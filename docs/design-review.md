# Review file of the circuit boards

_Version of 23 December 2026_

**This file asks for an opinion on 42 points before manufacturing a home robot with a lithium battery, used near children.** The points marked ★ may cause heating, fire or unwanted movement: they come first.

The schematics are at the draft stage. Nothing has been manufactured or measured. The five boards, charger included, were corrected and checked again on 23 December.

## The robot in brief

It is a 35 cm, 3.5 kg cat robot with two motorised wheels. It carries servos (neck, legs, tail), a Raspberry Pi 5 and a 3S lithium battery. It charges at 5 V, through USB-C or a dock.

| Element | Value |
| --- | --- |
| Battery | 3S, 9 to 12.6 V. Proposed: Keeppower 3S1P 18650, 4000 mAh, with protection |
| Allowed continuous current | 5.6 A, or 75% of the 7.5 A fuse |
| Wheels, 2 x DDSM210 | 1.1 A rated and 3.8 A stalled, per wheel |
| STS3215-C018 servos | 2.7 A stalled each, 14 V at most according to one seller |
| 5 V output, Pololu D24V50F5 | 5 A at most |
| Charging | 5 V, 1 A at the input at most, about 0.6 W of losses |
| Internal temperature used for the calculations | 45 °C |
| Touched surface | 45 °C at most |

The current path is: battery, fuse, electronic switch (Q1 and Q2), then two branches. One feeds the 5 V module. The other goes through the motor cut-off (Q3), then through a second cut-off reserved for the wheels (Q7 and Q10, back to back). All this power is on the front board.

## Existing designs compared

No existing board found covers the whole need. **Charging will start from the Texas Instruments reference design; the rest keeps our schematics, aligned with those of Waveshare.**

| Design | What it brings | Proposed decision |
| --- | --- | --- |
| [TIDA-050047](https://www.ti.com/tool/tida-050047), Texas Instruments | BQ25798 charger for 2 to 4 cells, USB-C, published schematic and manufacturing files | Reuse the charging block, with a simple 5 V input |
| [UPS Module 3S](https://files.waveshare.com/wiki/UPS%20Module%203S/Ups01.pdf), Waveshare | 3S protection (S-8254A), balancing, 5 V output. Same AO4407A transistors as ours, mounted in parallel pairs | Use as a model. Too large (60 x 93 mm), charges from 12.6 V, no temperature probe on the schematic |
| [DDSM Driver HAT (A)](<https://files.waveshare.com/wiki/DDSM-Driver-HAT-(A)/DDSM_Driver_HAT_(A)_Sch.pdf>), Waveshare | Official driver of our wheels: 5 V serial link, capacitors, surge protection | Reuse the 5 V signal adaptation |
| [General Driver for Robots](https://files.waveshare.com/wiki/common/General_Driver_for_Robots.pdf), Waveshare | 3S robot with Raspberry Pi and the same servos | Reuse the ideal diode between the 5 V and the Pi |

The BQ25798 meets several requirements by construction: stop if the temperature probe is missing, safety timer, two inputs isolated from each other. It requires a small 4-layer charger board and factory assembly. The board drawn measures 28 x 31 mm, like the planned space.

## How to answer

For each point, write "yes", "no" or "to change" in the last column, with a remark if needed. "Our opinion" gives our position, not a proof.

## Battery

| No. | To check | Planned or calculated value | Our opinion | Reviewer's opinion |
| --- | --- | --- | --- | --- |
| B1 ★ | Does the pack supply the necessary current? | 7.5 A continuous, 10 A peak | Not confirmed. One seller of the proposed pack states 8 A continuous, another 4 A: insufficient in that case |  |
| B2 ★ | Does the pack have its own protection: overcharge, deep discharge, overcurrent, short circuit, balancing? | Overcharge cut off between 4.25 and 4.30 V per cell, discharge between 2.7 and 3.0 V | Partial. Proposed pack: protections stated, but discharge cut off at 2.5 V per cell. Acceptable only if the cell datasheet allows it. Balancing not confirmed |  |
| B3 ★ | Do the cells and the pack have a test report? | IEC 62133-2 and UN 38.3 | The manufacturer states both. Reports for this pack to be requested |  |
| B4 ★ | Does the fuse protect the wires and the transistors? | 7.5 A blade, 32 V, at most 50 mm from the positive | Compliant on paper |  |
| B5 ★ | Do the wire and connector withstand the longest fault the fuse lets through? | AWG 16 and XT30 | To be confirmed: gauge of the pack wires unknown |  |
| B6 | Does the robot shut down cleanly before the pack cuts off? | Alert at 10.2 V, shutdown at 9.6 V, proposed values | Compliant on paper: the proposed pack cuts off at 7.5 V |  |
| B7 | Is the pack held, without an edge or screw against it, with room if it swells? | Closed compartment, V-0 filament | To be confirmed on parts |  |

## Charging

These points concern the BQ25798, taken from the Texas Instruments design.

| No. | To check | Planned or calculated value | Our opinion | Reviewer's opinion |
| --- | --- | --- | --- | --- |
| C1 ★ | Is the charger set for 3 cells, without a program? | PROG pin at 13.7 kΩ: 12.6 V, 750 kHz | Compliant with the datasheet |  |
| C2 ★ | Is the input current limited by a resistor, and not only by the program? | R2 and R3: about 0.9 A, 1.0 A at most. Without them, the charger may draw up to 3 A | Compliant by calculation |  |
| C3 ★ | Does charging stop if the battery is too cold, too hot, or if the probe is missing? | Stop at 0 and 45 °C, with R4 at 9.31 kΩ, R5 at 432 kΩ and a 103AT probe on the pack | Compliant by calculation. In return, slightly less complete charging from about 31 °C |  |
| C4 ★ | Does the timer let the charge finish, without extending it needlessly? | 12 h, counted at half speed when the input limits the current, so 24 h at most. About 11.5 h for 4 Ah | Compliant for 4 Ah. Long duration but low current |  |
| C5 ★ | With USB-C connected, do the dock contacts stay without voltage, and vice versa? | Two pairs of back-to-back AO3400A, Q1 and Q2, Q3 and Q4 | Compliant on the schematic |  |
| C6 | What happens if the robot stays on while charging? | The Pi may consume more than the 4.5 W received: very slow or endless charging | Robot asleep during charging, to be validated |  |
| C7 ★ | Does the shell stay below 45 °C during charging? | 38 °C estimated with 0.6 W of losses | To be measured |  |
| C8 | Is the USB-C protected and recognised as a simple 5 V consumer? | 5.1 kΩ on CC1 and on CC2, surge protection | Surges: SMF5.0A on each input. Proposed connector: Pololu 2585, with its two 5.1 kΩ resistors |  |
| C9 ★ | Is the wire between charger and battery protected? | F7: 1.1 A at 23 °C, about 0.9 A at 45 °C, for about 0.4 A of charging | Corrected on the schematic |  |

## Power and motors

| No. | To check | Planned or calculated value | Our opinion | Reviewer's opinion |
| --- | --- | --- | --- | --- |
| P1 ★ | Does the power transistor stay cool enough? | AO4407A on our small board, 100 °C/W assumed: 100 °C at 5.6 A and 144 °C at 7.5 A, for 150 °C at most. AON6407: 65 and 82 °C | Margin too small: AO4407A replaced by AON6407 for all the power |  |
| P2 | Is the gate voltage sufficient at 9 V and limited at 12.6 V? | 6.1 to 8.5 V simulated, for 25 V at most | Compliant |  |
| P3 ★ | Is the start-up gradual enough? | 35 A simulated before correction, 4 A after, with 500 µF assumed | Corrected on the schematic, with the simulated values |  |
| P4 ★ | Is the current from wheels pushed by hand blocked? | Up to 18 V on the servos before correction, 0 V after, in simulation | Corrected: Q7 and Q10 back to back |  |
| P5 ★ | Where does the braking energy go if the pack protection opens? | About 2 J at 1.1 m/s, absorbed only by the SMBJ13A diode | **Opinion requested**: is the diode enough, or a brake resistor? |  |
| P6 ★ | Does a transistor stuck closed create a danger? | Q3 or Q7: the other cut-off stays active. Q2: the switch no longer cuts off, the battery must be unplugged | Acceptable in our opinion |  |
| P7 ★ | Are the wheels cut off without a program when the charger is connected? | Q9 forces the command to zero, cut-off in about 45 ms | Compliant on the schematic |  |
| P8 ★ | Does each output have a suitable fuse? | Bourns MF-MSMF200/16X: 2 A at 23 °C, about 1.7 A at 45 °C, 16 V at most. Stalled servo: 2.7 A. Calculated recovery: 1.7 A for both legs, at least 1.5 A for the tail | Opinion requested: keep 2 A everywhere? The legs (F3) are at the limit, but only for a few seconds. A 2.6 A model is only sure to trip at 5 A, too much for the 3 A contact of connector J4. If the tests show trips: one fuse and one connector per leg. Servo torque limited by program as well |  |
| P9 | Do the surge diodes really protect the servos? | SMBJ13A: conducts from 14.4 V, 21.5 V under high current. Servos: 14 V at most | Protects only against short peaks |  |
| P10 ★ | Is a reversed battery without consequence? | Keyed XT30, Q1 blocks on the robot side. The charger is not protected | To be confirmed for the charger |  |
| P11 | Do the capacitors have a voltage margin? | C1: 25 V for 12.6 V. Ceramics on the battery side: X7R, 50 V | Corrected in the component list |  |

## 5 V supply and commands

| No. | To check | Planned or calculated value | Our opinion | Reviewer's opinion |
| --- | --- | --- | --- | --- |
| L1 | Does the 5 V reach the Pi high enough? | About 4.65 V at worst at 4 A, with the module at its lower limit of 4.8 V | Small margin, to be measured |  |
| L2 ★ | Does a charger connected to the Pi by mistake send current back into our 5 V module? | [Case planned by Raspberry Pi: LM74700 ideal diode and AON6354, about 20 mV of drop](https://pip-assets.raspberrypi.com/categories/1215-raspberry-pi-hat/documents/RP-008281-DS-2-hat-plus-specification.pdf) | Corrected on the schematic |  |
| L3 | Can the USB of the RP2350 power the robot from a computer? | Schottky diode D8 between the 5 V and the RP2350-Zero | Corrected on the schematic |  |
| L4 | Does the button start and stop the Pi cleanly? | HOLD keeps the 5 V, PI\_OFF requests the shutdown | Compliant on the schematic |  |
| L5 ★ | Do the motors stay off during a processor restart? | 4.7 kΩ pull-downs, low value because of a known defect of the RP2350 A2 | Compliant on the schematic |  |
| L6 ★ | Do the motors stop if the program freezes? | Watchdog, less than one second | To be programmed. **Opinion requested**: is a circuit needed too? |  |
| L7 | Is the serial link of the wheels at 5 V or 3.3 V? | Not written in the datasheet. The official driver adapts to 5 V | Corrected: 74AHCT1G125 and 1 kΩ on the way out, 1 kΩ on the way back |  |
| L8 | Does the servo bus work cleanly at 1 Mbit/s? | 220 Ω in series, 10 kΩ pull-up to 3.3 V | To be checked with an oscilloscope |  |
| L9 | Do the voltage measurements power the RP2350 when off? | About 0.1 mA through the internal diode of the input | Acceptable, to be measured: less than 0.5 V on the 3.3 V |  |
| L10 | Are the small transistors driven properly? | 2.7 V gate, 1.5 V threshold at most, about 1 mA | Compliant, fan corrected (AO3400A) |  |

## Layout, connections and manufacture

| No. | To check | Planned or calculated value | Our opinion | Reviewer's opinion |
| --- | --- | --- | --- | --- |
| T1 | Clearances, drills and distances to the edge | At least 0.16 mm between tracks, 0.125 mm required by AISLER | Compliant. For the reviewer: compare the BQ25798 footprint (KiCad library, RQM0029A) with Texas Instruments' dimensioned drawing. Head in 2 layers, the others in 4 |  |
| T2 ★ | Copper width for the current | 3 A per mm at most, except 4.4 A per mm over 1 mm between Q1 and Q2, at 8 A. Vias: 1.7 A at most | Corrected, acceptable over such a short length |  |
| T3 ★ | Cooling of the power transistors | AON6407: 55 °C/W at most on 6.5 cm² of 70 µm copper. Our copper will be smaller and thinner, hence the 100 °C/W assumed | **To be checked first, with P1. 9 vias of 0.25 mm under each transistor, between the solder paste windows** |  |
| T4 ★ | Current per connector contact | PH: 2 A per contact with AWG 24 wire, three contacts to the Pi. ZH of the wheels: connector imposed by the motor | To be confirmed for ZH |  |
| T5 ★ | Power and ground contacts between the two board halves | 2 for the 5 V module, 1 for the battery to charging, 2 for charging, 8 for ground, 1 for the 5 V | Compliant on paper, 1.3 A per contact at most |  |

## Final opinion

- [ ] Battery and charging accepted
- [ ] Power board accepted
- [ ] Manufacture possible, remarks handled
- [ ] Presence planned for the first battery connection and the first charge

Name, date and remarks:

## Documents to attach

- PDF schematics and KiCad files of the corrected boards
- [Board validation](board-validation.md): faults found, checks and assumptions
- [Test plan](board-tests.md): 87 tests
- Datasheets of the chosen battery pack and charger

## References used

IPC-2221 for copper, IPC-A-610 class 2 for solder joints, EN IEC 62368-1 for safety, IEC 62133-2 for the cells. Their paid texts were not consulted. These are references for a personal project, not a certification.

## Sources

- Charging: [BQ25798 datasheet](https://www.ti.com/lit/ds/symlink/bq25798.pdf), [charging temperatures, Texas Instruments](https://ti.com/lit/pdf/slyt365)
- Fuse used at 75%: [Littelfuse guide](https://info.littelfuse.com/hubfs/Fuseology%20Design%20Guide.pdf)
- Soft start and reverse blocking: [TI note SLVA716](https://ti.com/lit/slva716), [TI note SLVA670](https://ti.com/lit/slva670)
- Transistors: [AO4407A](https://www.aosmd.com/sites/default/files/res/datasheets/AO4407A.pdf), [BSS138](https://www.onsemi.com/pdf/datasheet/bss138l-d.pdf)
- [AON6407](https://aosmd.com/sites/default/files/res/datasheets/AON6407.pdf): power transistor chosen
- Protection: [SMBJ](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/Littelfuse_5F00_TVS_5F00_Diode_5F00_SMBJ_5F00_Datasheet.pdf_2D00_1108540.pdf), [1812L resettable fuse](https://dtsheet.com/doc/1457912/datasheet)
- Motors: [DDSM210](https://waveshare.com/wiki/DDSM210), [ST3215-HS](https://www.waveshare.com/wiki/ST3215-HS_Servo_Motor)
- 5 V module: [Pololu 2851](https://www.pololu.com/product/2851)
- RP2350: [input defect and 5 V tolerance](https://www.raspberrypi.com/news/rp2350-a4/), [measurement inputs](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-2-pico-2-datasheet.pdf)
- Connectors: [JST PH](https://www.digikey.at/de/resources/datasheets/jst/ph-series-datasheet)
- Manufacture: [AISLER rules, 4 layers](https://community.aisler.net/t/4-layer-1-6mm-enig-design-rules/3733)
