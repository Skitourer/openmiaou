# Validation of the circuit boards

_Version of 23 December 2026_

**The boards are not ready to be manufactured.** The pinouts and the links between boards are consistent. The twelve points found are handled in the files of 23 December, charger board included. The review by a qualified person remains to be done. Everything comes from calculations and datasheets: no real board has been tested.

## Faults found and corrections

| No. | Fault found | Consequence | Proposed correction |
| --- | --- | --- | --- |
| 1 | The wheel cut-off blocks the current in one direction only | Robot pushed at more than about 4 km/h: the wheels act as generators and exceed the 12.6 V allowed by the servos (up to 18 V simulated) | Two back-to-back transistors on the wheels, surge protection on the wheel side, and SMBJ13A instead of SMBJ15A on the servo side |
| 2 | Start-up of motors and servos too abrupt | Simulated peak of 35 A, with 500 µF assumed: the battery protection may trip | On Q3 and Q7: 47 kΩ gate, 220 nF gate-source, 22 nF gate-drain. Simulated peak: 4 A |
| 3 | 10 A battery fuse too strong for the transistors | At 10 A continuous, about 180 °C calculated for a limit of 150 °C | 7.5 A fuse and AON6407 transistors: about 82 °C at 7.5 A, with a cautious cooling assumption. The AO4407A would stay too close to its limit |
| 4 | The 5 V of the RP2350-Zero is connected directly to its USB port | Connecting a computer would power the whole robot through its USB port | A Schottky diode, as on the head board |
| 5 | Four outputs without their own protection: head, collar, fan, charging module | A pinched wire may heat up without anything cutting off | One resettable fuse per output: about 2 A for the head, 0.5 A for the collar and the fan, 1 A for the module |
| 6 | 1812L200/16 resettable fuse suspended at Littelfuse, limited to 16 V, and derated to about 1.5 A at 45 °C | Uncertain supply, possible cut-off of the legs while getting up | Choose a supported model, then measure the real current of the legs |
| 7 | Fan transistor (BSS138) driven too low | Up to 10 Ω at 2.75 V: slowed fan | Transistor designed for 2.5 V, type AO3400A, same package |
| 8 | Narrow copper towards the tail fuse, and between Q1 and Q2 | Local heating | Widen these two passages in the 4-layer version |
| 9 | No blocking between our 5 V and the Raspberry Pi | A charger connected to the Pi by mistake would feed our 5 V module backwards | A low-drop ideal diode, as on the Waveshare boards compared |
| 10 | Wheel link at 3.3 V | The official driver works at 5 V: commands could be misread | One 74AHCT1G125 per wheel on the way out, 1 kΩ in series on the way back |
| 11 | Charging module not chosen | Temperature, duration and USB-C to dock isolation not guaranteed | Reuse the BQ25798 block of the TIDA-050047 design, limited to 1 A by a resistor |
| 12 | Incomplete component list | An assembler could fit unsuitable capacitors | Add manufacturer reference, voltage and type: X7R, 50 V on the battery side |

Touch-ups made after checking the corrected boards, then checked again:

- **Charging temperature:** charging stops at 45 °C, no longer at 60 °C, by calculation.
- **Fuse F6:** moved, its pads no longer pass under the neighbouring connectors.
- **BQ25798 charger:** two capacitors moved closer. Its footprint comes from the KiCad library: the reviewer must still compare it with Texas Instruments' dimensioned drawing.

Two points remain to be settled with the choice of parts:

- **Wheels and battery.** Waveshare states 9 to 28 V on one page and 11 to 22 V on another. A 3S battery goes down to about 9 V: behaviour below 11 V is to be tested.
- **USB-C and dock.** The two 5 V inputs must be isolated from each other. Otherwise, the dock contacts would be live as soon as the USB-C is connected.

## Checks done by calculation

The standards serve as references, without certification. Their paid texts were not consulted.

| Check | Reference | Result |
| --- | --- | --- |
| Schematics: connections, pinouts, cables between boards, idle states | Manufacturers' datasheets | Five boards: 357 successful checks, no discrepancy. Schematic and board identical pin by pin |
| Layout: clearances, drills, edges | [AISLER rules, 4 layers](https://community.aisler.net/t/4-layer-1-6mm-enig-design-rules/3733) | No clearance, drill or connection fault. Remaining remarks on printed texts and 8 ground connections with a single spoke |
| Power copper | IPC-2221 | Drops of 78 mV at most. At most 3 A per mm, except 4.4 A per mm over 1 mm between Q1 and Q2 |
| Start-up, cut-off, charging | ngspice simulation | With the corrected values: peak of 4 to 5 A, wheels cut off in about 45 ms when the charger arrives, 0 V on the servos when the wheels are pushed |
| Motors off when the program is not running | Safety by default | Compliant on the schematic: MOVE, HOLD and ROUES pulled to zero |
| Battery reversal | Safety by default | Blocked by Q1 on the schematic, but not for the charging module |
| Electric shock | EN IEC 62368-1 | 12.6 V, far below 60 V DC. The real risk is heating and fire |

These results apply to the corrected boards: head in 2 layers, the other four in 4 layers.

## Tests on receipt

The detailed tests, with the expected values and a column to fill in, are in the [test plan of the circuit boards](board-tests.md).

## What this does not prove

A qualified person must still review the battery, the charging and the power board. The dock circuit and the USB-C connector are not chosen, so not checked. For the battery, ask for a pack with built-in protection and cells compliant with IEC 62133-2.

The simulations assume the capacitance of the motors, the resistance of the battery and simplified transistor models. The module footprints are to be compared with the real parts, using a 1:1 printout.

## Sources

- DDSM210 wheels: [characteristics and 9 to 28 V voltage](https://waveshare.com/wiki/DDSM210), [motor constants](https://www.waveshare.com/ddsm210.htm), [11 to 22 V voltage](<https://www.waveshare.com/wiki/DDSM_Driver_HAT_(A)>)
- [ST3215-HS servos](https://www.waveshare.com/wiki/ST3215-HS_Servo_Motor)
- [AO4407A transistor](https://www.aosmd.com/sites/default/files/res/datasheets/AO4407A.pdf) and [BSS138](https://www.onsemi.com/pdf/datasheet/bss138l-d.pdf)
- 1812L200/16 fuse: [values](https://dtsheet.com/doc/1457912/datasheet), [status at Littelfuse](https://littelfuse.com/products/polyswitch-resettable-pptcs/surface-mount/1812l/1812l200_16.aspx)
- [RP2350-Zero schematic](https://files.waveshare.com/wiki/RP2350-Zero/RP2350_Zero.pdf)
- [Pololu 5 V module](https://www.pololu.com/product/2851) and [LSM6DSO module](https://www.pololu.com/product/2798)
