# Wiring plan of the cat robot

_Version of 22 December 2026_

A small board in the head drives the eyes, the ears and touch. Only the camera ribbon and 7 wires then cross the neck.

## Overview

```mermaid
flowchart TB
  subgraph head[Head]
    CAM[Camera<br/>Camera Module 3]
    HB[Head board, ESP32-S3<br/>eyes, ears, touch]
    EYES[2 eyes, 2 ears]
    TOUCH[Touch, microphones]
    HS[Head servo]
  end
  subgraph body[Body]
    PI[Raspberry Pi 5<br/>vision, voice, decisions]
    MB[Body board<br/>charging, 5 V, balance, servo bus]
    BAT[3S battery<br/>fuse, protection]
    ACT[2 wheels, 5 servos<br/>neck, legs, tail]
    CHG[USB-C and bowl]
    DIST[Distance sensor]
  end
  CAM -- camera ribbon --> PI
  HB -- 5 V and serial, 4 wires --> PI
  HS -- bus, 3 wires --> MB
  HB --- EYES
  TOUCH --- HB
  PI --- MB
  BAT --- MB
  MB --- ACT
  CHG --- MB
  DIST --- MB
```

The eye screens need short wires. Driving them from the body would send at least 13 more wires through the neck.

## Cable list

The wire gauges are starting choices, to be confirmed against the component datasheets.

| Cable | From | To | Conductors | Gauge | Connector | Length to plan |
| --- | --- | --- | --- | --- | --- | --- |
| Camera ribbon | Camera | Pi 5 | One piece, 15 pins (16 mm) to 22 pins (11.5 mm) | Flat ribbon | Clipped on both sides by a latch, no soldering | 300 mm |
| Head link | Head board | Pi header board | 4: 5 V, ground, transmit, receive (serial) | AWG 24 and 28 | JST-PH 4 pins on both sides | 300 mm |
| Bus, neck branch | Body board | Neck servo, then head servo | 3: power, ground, data | AWG 22 | 5264 3 pins | 300 mm |
| Bus, leg branch | Body board | 2 leg servos | 3 | AWG 22 | 5264 3 pins | 100 mm each |
| Bus, tail branch | Body board | 2 tail servos | 3 | AWG 22 | 5264 3 pins | 300 mm |
| Wheels | Body board | 2 wheel motors | 4 per wheel | Motor cable | ZH 1.5 mm 4 pins at both ends, connector on the side of the motor | 80 mm |
| Battery | Battery | Body board | 2 for power, 2 for the temperature probe | AWG 16 for power | XT30 and JST-ZH 2 pins (probe) | 80 mm |
| Pi power supply | Body board | Pi header board | 3 pairs of 5 V and ground | AWG 24, 3 wires per pole | JST-PH 10 pins on both sides | 150 mm |
| Body data | Body board | Pi header board | 4: ground, shutdown, transmit, receive, in the same cable as the power supply | AWG 28 | Same JST-PH 10-pin connector | 150 mm |
| Loudspeaker | Amplifier, under the Pi header board | Loudspeaker | 2 twisted | AWG 24 | Small in-line connector, accessible with the chest open | 100 mm |
| Eyes | Head board | 2 screens | 8 per screen | Cable supplied | PH 2.0 mm on the screen side, soldered on the board side | 100 mm |
| Ears | Head board | 2 micro servos | 3 per servo | Cable supplied | 2.54 mm header | 80 mm |
| Head and back touch | Copper pads | Head board, body board | 2: pad and ground | AWG 28 | JST-PH 2 pins on the board side | 80 mm (head), 250 mm (back) |
| Light collar | Body board | Collar | 3 | AWG 24 | JST-PH 3 pins on the board side | 270 mm |
| Charging: USB-C and bowl, a single cable | Connector holder | Body board | 4: USB 5 V, dock 5 V, ground (2). Detection stays on the connector holder | AWG 24, 1 wire per input | JST-PH 4 pins on the board side | 50 mm |
| Distance sensor | VL53L5CX | Body board | 5: power, ground, I2C (2), standby | AWG 28 | Soldered on the sensor side, JST-PH 6 pins on the board side | 80 mm |
| Main switch and on/standby button | Back plate | Body board | 4: 2 per contact | AWG 28 | Soldered on the button side, JST-PH 5 pins on the board side, one unused | 350 mm |
| Battery charging | Charger board | Body board | 6: USB 5 V, dock 5 V, ground (2), probe, battery + | AWG 24 | JST-PH 6 pins on both sides, lying flat on the charger board | 150 mm |

**Camera ribbon.** Take the recent version of the official 300 mm "Standard-Mini" ribbon, narrow over almost its whole length ([change of August 2025](https://pip-assets.raspberrypi.com/categories/1267-pcn/documents/RP-009201-PC-1-15%20to%2022%20pin%20camera%20cables%20Rev%202.pdf)). Contacts towards the network ports on the Pi 5 ([Arducam](https://arducam-doc.pages.dev/Raspberry-Pi-Camera/Native-camera/Quick-Start-Guide)), towards the board on the camera ([Raspberry Pi](https://www.raspberrypi.com/quickstart/raspberry-pi-camera-module-3/)). This orientation requires a single fold, in a soft loop, above the Pi. The short ribbon supplied with the camera is not enough.

**Fan.** It connects to the Pi header board with 2 AWG 28 wires and a JST-PH 2-pin connector, 80 mm. The role of each pin is in [Circuit boards of the cat robot](electronics.md).

**Expansion board (V2).** It connects to the Pi header board with a ready-made 4-wire cable (JST-SH, Qwiic pinout): ground, 3.3 V, SDA, SCL. The connector stays empty in V1.

Each cable is connected right after its component is fitted. Two exceptions: the Pi and charger board cables plug into the body board before it is fitted, because their connectors are hidden afterwards. The body board is therefore fitted early, in this order: legs, tail, body board, battery wire (free end insulated), tilt, right motor, left motor, Pi, charger board, fan, buttons, loudspeaker, sensor, neck, head, back touch, collar, charging connectors. The body board connectors are spaced for adult fingers, checked one by one in the 3D model. Details are in the [assembly guide](assembly.md).

## Crossing the joints

The neck is the difficult point: it turns 70° on each side.

- **Neck, left and right.** The wires and the ribbon pass flat in front of the servo, in an 18 x 7.5 mm slot, the ribbon in front and the wires behind. The ribbon is held by a slot at the front of the shelf. It keeps at least 18 mm of slack with the head straight; turning by 70° uses about 8 (calculated, not tested).
- **Head, up and down.** The ribbon bends in its flexible direction, through a notch in the front edge of the neck. Its calculated radius does not go below 9 mm, from -40° to 15°.
- **Tail, lift.** Three wires pass close to the hip axis, with 15 mm of slack.
- **Tail, tilt.** No wire crosses it: the servo is in the hip.
- **Legs and wheels.** No wire crosses a joint.

Each cable is tied on both sides of its loop, so that tension never pulls on a connector. The head on its stand will be used to test the neck ribbon: it is the most fragile part. A USB camera with a round cable would be the fallback.

## Power supply and safety by default

The principle: everything is off as long as no hardware condition allows the current. No software is involved in this protection.

### Bowl dock

Set aside for now: the contacts stay on the robot, the dock will be resumed later. A magnet enclosed in the robot closes three sealed contacts in the bowl. Two of them wake up the USB-C charger, which [supplies no voltage until it detects a device](https://www.renesas.com/en/support/engineer-school/usb-power-delivery-03). The third, with a 1 kΩ resistor in the robot, enables an electronic switch limited to about 1.3 A.

| Situation | What is planned (calculated, not tested) |
| --- | --- |
| Empty bowl, dry or wet | No magnet: the charger is not woken up, 0 V on the pins |
| Coin or paper clip between two pins | No magnet: 0 V |
| A single fault (welded contact, shorted switch) | Still 0 V without a magnet |
| Magnet placed very close and a lot of water, without the robot | 5 V possible, current limited to about 1.3 A |
| Robot arriving | Ground and 5 V touch first, detection last |
| Robot leaving | Detection opens first, which aims to avoid sparks |
| Short circuit during charging | The switch opens and stays open until the robot leaves; a resettable fuse doubles the protection |
| Robot contacts touched outside the bowl | The battery is isolated by two barriers in series: the charging circuit and a diode |

The robot's contacts are recessed in three 13 x 6.6 mm slots. The 5 V and the ground are at the two ends, 34 mm apart. Charging is limited to about 5 V and 1 A so that the shell stays lukewarm, so rather overnight, with the robot off. Faster charging, up to 5 V and 3 A, would require moving the charger board away from the shell.

Remaining risks: water spilled during charging touches contacts at 5 V and may corrode them. The bowl must never contain water. The pins stick out 6 mm from their rounded noses and must retract when pressed. 52 x 27 mm board, to be varnished and reviewed by a qualified person before first power-up.

### In the robot

- Battery with a built-in protection circuit, temperature probe (10 kΩ, type 103AT) and 7.5 A fuse as close as possible to the positive terminal.
- One resettable protection per branch: neck, legs, tail, left wheel, right wheel. The wheels also have their own cut-off, active as soon as the charger is connected.
- Main switch at the top of the back, recessed from the shell. It drives a power transistor on the body board, which cuts everything downstream. It therefore does not carry the motor current, and four thin wires are enough. If its cable unplugs or breaks, the robot turns off.
- On/standby button next to it: one press asks the Raspberry Pi to shut down cleanly, then the board cuts its 5 V. To be used before the main switch, so as not to damage the memory card.
- The input of the body board stays connected to the battery even with the switch off. To open the robot or store it for a long time, unplug the battery too.
- The battery and the charging must be reviewed by a qualified person before first power-up.

## To check before ordering

- [ ] Voltage of the wheel motors: the datasheet gives 11 to 22 V, then 9 to 28 V in its user guide. A 3S battery drops below 11 V at the end of its charge.
- [ ] Balance with the real wheel motors: they have no torque command, only speed, position and open loop. To be tested from the rolling base step.
- [ ] Bowl board: 0 V without the robot, dry then with water, with the chosen charger and both plug orientations. Distance at which the magnet closes the contacts, to be measured.
- [ ] Endurance of the ribbon at the neck: a few thousand back-and-forth movements on the stand.
- [ ] Current of the ears, powered by the 5 V of the head cable.
- [ ] Schematic of the main switch transistor, to be reviewed with the battery: peak motor current, leakage current when off, behaviour during charging.

## Sources

- [DDSM210 motor datasheet](https://waveshare.com/wiki/DDSM210), Waveshare
- [22 to 15 pin ribbon, 300 mm](https://www.adafruit.com/products/5819), Adafruit
- [USB-C detection](https://www.renesas.com/en/support/engineer-school/usb-power-delivery-03), Renesas: the output stays at 0 V until detection
- [BQ25792 charger](https://ti.com/document-viewer/lit/html/SLUSDG1), Texas Instruments: same family as the BQ25798 chosen to charge the 3S battery from 5 V
- [R1933A switch](https://www.gotronic.fr/art-interrupteur-r1933a-4211.htm), GoTronic: 19 x 13 mm cut-out, €0.90
- [R1381B push button](https://www.gotronic.fr/art-bouton-poussoir-r1381b-33055.htm), GoTronic: 5 mm hole, €1.50
- [Transistor switch](https://www.pololu.com/product/2815), Pololu: example of a ready-made board, 4.5 to 40 V, 16 A
