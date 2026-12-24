# Assembly and maintenance of the cat robot

_Version of 22 December 2026_

The robot, 35 cm high, is assembled in ten steps, with a test at the end of each electronic module. The shells come last, and all the body connectors remain accessible from the front.

## Access for maintenance

The wiring is reached by unclipping the collar and removing two screws. Before any opening: robot shut down with the on/standby button, main switch on the back off, USB-C unplugged, robot out of the dock.

| To reach | Remove | Screws |
| --- | --- | --- |
| Battery | The hatch, under the belly | 2 |
| Connectors, body board, loudspeaker, distance sensor | The collar (clip), then the chest towards the front, legs raised | 2 |
| Screens, camera, head board | The mask, with 2 screws from the rear. For the head board, also the ears, their hubs and the skull | 2, or 8 for the board |
| Whole head | The chest and the neck connector, then the ribbon on the camera side (it stays on the Raspberry Pi), the ears and their hubs, the skull, the mask and the yoke screws | 16 |
| Raspberry Pi, back buttons | The chest, then the tail, then the back shell towards the rear | 6 |
| Hip and its two servos | As for the Raspberry Pi, then the wheels, the legs, the side cheeks, the motors, the linkage screw and the two axles | 29 |

The back shell is the only one that requires removing something else: the tail, held by one screw on each side. The buttons stay on the chassis, nothing needs unplugging.

## Assembly order

Move on to the next module only if the test of the current module is good. The battery only comes at the end: all the tests are done on a current-limited bench power supply.

All the screws, inserts and nuts are in the [3D model](../hardware/mechanical/robot/), with their real length and real head. The head shape matters: do not replace a countersunk or button-head screw with a cap-head screw.

1. **Chassis, upside down on the table.** Set the inserts. Prepare 4 standoffs of 45 mm: one 30 mm female-female and one 15 mm male-female screwed end to end, with threadlocker. Screw them, 30 mm part against the chassis, with countersunk M3 x 8 screws, sunk by 0.2 mm: a protruding head would prevent the leg servos from sitting flat. Fit the two leg servos and their clamp (2 countersunk M3 x 10 screws each, to let the board through), then **plug in their cable**. Fit the tail servo, already equipped with its crank (4 M3 x 6 screws on the table, then 2 M2 screws from the left), then **plug in its cable**. Let the two free ends stick out towards the front. Test: each servo answers to its number.
2. **Battery frame and body board.** First measure the voltages of the board on the table, then plug in the Raspberry Pi cable and the charger board cable: these two connectors will be hidden afterwards. Screw the frame (2 screws on each side). Slide the board in from the front, its rear part in the grooves of the frame, then 2 M2.5 x 8 screws at different heights. Then **plug in** the leg and tail cables, the battery probe, then the battery wire, whose free end stays empty under an insulating cap.
3. **Hip.** On the table: linkage in the right side of the hip (washer, button-head M3 x 8 screw), tilt servo (3 M2 screws) and tail hub (4 M3 x 6 screws, screwdriver straight). Slide the hip between the arms of the chassis, insert an axle on each side (2 button-head M3 x 8 screws per axle, otherwise the back shell rubs on them), then connect the linkage to the crank: plain bushing, washer, button-head M3 x 10 screw through the hole in the right side. **Plug the tilt servo** into the tail servo. Test: the hip goes up and down without a tight spot.
4. **Wheel motors, one side after the other.** On the table: 1 M3 insert in the plate for the side cheek, supplied cable plugged into the motor, then plate screwed on (3 self-tapping 2.5 x 10 screws for plastic). Hook the plate at the bottom of the chassis and lock it with 2 M3 screws at the top (M3 x 10 in the insert, M3 x 6 in the nut). **Plug the motor into the board**, then move to the other side. Test: each wheel turns.
5. **Raspberry Pi, chassis the right way up.** Screw the Pi (4 screws), **plug in the camera ribbon, the Pi header board with its amplifier glued underneath, then the cable coming from the board**, tied in the front slot. The ribbon is a single 300 mm piece: clip its narrow end (11.5 mm) here, contacts towards the network ports, and leave the wide end free, upright. Bend it once, in a soft loop, to bring it to the front. On the table, set 3 M3 inserts in the shelf, then the fan, label facing outwards, and its duct (3 M3 x 16 screws). Screw the charger board onto its mount, connector facing the front (4 M2.5 x 8 screws), fit the peg of the mount into the chassis, to the left of the Pi, lock it (1 M3 x 8 screw), then plug in from the front the waiting cable, coming from the body board. Hold the shelf above the standoffs, plug the head cable and the fan into the Pi header board while a hand still fits. Thread the ribbon through the slot at the front of the shelf, then lay the shelf and screw it (4 M3 x 8 screws), holding the ribbon aside by hand for the screwdriver. Test: the Pi starts, joins the Wi-Fi, and the air comes out on the right.
6. **Buttons, loudspeaker, sensor.** Each is prepared on the table, screwed on, then **plugged in immediately**:
   - button plate at the rear (wires already soldered, 2 M3 x 16 screws), wires routed under the servos to the 5-pin connector;
   - loudspeaker in its mount (bar, 2 M2.5 x 10 screws) and distance sensor on its own (2 M2 x 8 screws), fixed together with 2 M3 x 12 screws. The small in-line connector of the loudspeaker is plugged in at the front, held in the hand.
7. **Head, already tested on its desk stand.** Refit the neck servo and its clamp (2 screws), **fit the neck connector and run its cable down to the board**. Lower the neck around the ribbon, whose 16 mm wide end goes through the slot, then screw it (4 M3 x 6 screws from above), then the head servo (2 M2 screws in each side) and **plug in its cable**. Lower the head chassis around the ribbon (3 M3 x 6 screws on each side), **clip the ribbon to the camera, contacts towards the board, then route the neck cable behind it and plug it in**, then close the mask and skull (2 screws). For each ear: screw the hub onto the shaft with the screw supplied with the servo, slip the ear on, then lock it with 2 M2 x 6 screws at the rear.
8. **Back shell, cheeks, tail.** The shell slides in from the rear (2 M3 x 10 screws from below, as for the chest; the 4 inserts in the slanted columns of the frame must be sunk 1.6 mm below the bottom edge, otherwise they push the shell away); **plug in the collar and back touch wires immediately**. Slide a side cheek in on each side, from the front, tongue under the edge of the back, then 1 M3 x 6 screw. On the table, finish the tail: the tip fits 18 mm into the base (1 M3 x 8 screw on each side), then the pad is screwed from below (M3 x 12). Fit the tail into its hub, flat facing up, until the shoulder touches, then one M3 x 8 screw on each side.
9. **Chest and collar.** Screw the connector holder (USB-C connector, three contacts, 6 x 12 mm magnet slid in from the rear and glued on the table) into the frame, 2 M2.5 x 10 screws, and plug in its cable. It only comes now because it obstructs access to the lower row of connectors. Test: switch off, no voltage after the board. Check that no cable is pinched, slide the chest in from the front (2 screws from below), then plug in and clip on the collar, opening towards the rear.
10. **Legs, wheels, battery.** Present each leg from the front, then push it onto its shaft: the motor prevents sliding it in from the side (3 M3 x 6 screws at the bottom of the wells). Prepare each wheel on the table: 3 inserts, 3 M3 x 25 grub screws flush, the tyre, then the hub cap (3 M3 x 10 screws from the inside). Lay the robot down, turn the wheel until its 13 ribs enter the recesses of the motor, then tighten the 3 grub screws through the tyre, with a 1.5 mm key. The battery comes very last: run its wires down one of the two notches in the frame, left or right depending on the end they come out of, move the board cable aside, then close the hatch (2 screws).

**Clipping the ribbon.** At both ends, nothing is soldered: gently pull the latch, slide the ribbon in straight to the bottom, push the latch back ([Raspberry Pi method](https://www.raspberrypi.com/quickstart/raspberry-pi-camera-module-3/)). Always with the Raspberry Pi off. Never make a sharp fold.

The first step of the project is the [head on its desk stand](../hardware/mechanical/head-stand/). The Raspberry Pi, its shelf and the neck servo will then move as they are from the stand to the body, because the holes are the same.

## Charging bowl

Set aside for now: the contacts stay on the robot, the bowl will be resumed later. The assembly was simulated in 3D. The board must first be reviewed by a qualified person.

1. **Board, on the table.** Solder the sockets of the three pins at the right height: 10.9 mm in front of the board for the two outer pins, 9.4 mm for the middle one. Varnish the board, except the pins and the connector. Test: 0 V without a magnet.
2. **Arm.** Set 4 M3 inserts, 2 below and 2 behind. Slide the board in from the rear, pins in their noses, then 4 M2.5 x 6 screws.
3. **USB-C cable.** Plug it in and route it out at the bottom.
4. **Cover.** Slide it under the edge of the roof, then 2 M3 x 8 screws.
5. **Base.** Place the arm on it, then 2 M3 x 8 screws from below. Tie the cable with a cable tie. Test: wet bowl without the robot, still 0 V.

## Keying of the head

Each reversed assembly was tried in the 3D model of the [head on its stand](../hardware/mechanical/head-stand/).

| Part | What prevents the mistake |
| --- | --- |
| Stand bridge | An offset column: only 2 holes out of 4 line up when reversed |
| Raspberry Pi | A stud blocks the USB ports |
| Neck shelf | Different hole spacings front and rear |
| Neck servo | Its clamp does not go down if the horn is at the rear |
| Head servo | A boss on the yoke refuses the horn on the left |
| Head board | Two offset holes |
| Camera | The mask does not close if it is upside down |
| Front shell of the stand | Its slots only fit at the front |

The ears have an offset tenon: a left ear does not fit a right hub. Two parts only have a visual mark: the neck on its horn (slot towards the front) and the servo adapter (connector towards the rear).

## How the internal parts are held

Each component was pushed in the six directions in the 3D model. Everything that could move was given a stop, a screw or a housing.

| Part | What holds it |
| --- | --- |
| Battery | Frame around it, hatch below, two stops above, 1 mm foam. Housing drawn for a pack of 70.1 x 55.5 x 19.2 mm |
| Body board | Grooves of the frame for the rear part, 2 M2.5 screws for the front part |
| Loudspeaker | Two slides, a bar screwed over it, mount held by 2 M3 screws |
| USB-C connector and contacts | Connector holder screwed to the frame: two stops behind the USB-C breakout take the push |
| Tail servo | Cheeks, rear returns and 2 M2 screws |
| Tail tilt servo | Rails, stop and 3 screws in the hip |
| Hip | Two 8 mm axles, each screwed to the chassis with 2 M3 screws; a linkage connects it to the tail servo |
| Tail | Tenon with a flat in a hub screwed to the servo (4 M3 screws), one M3 screw on each side |
| Tail tip | 18 mm tenon with a flat in the base, one M3 x 8 screw on each side |
| Tail pad | Centred by a stud, one M3 x 12 screw from below, head sunk by 6 mm; to be replaced when worn |
| Side cheeks | Tongue under the edge of the back shell, motor disc in the middle, one M3 screw in the plate. They stay in place when the chest is removed |
| Back switch and button | Clips for one, nut for the other, on a plate screwed to the chassis with 2 M3 screws |
| Leg servos | Clamp and central stop; 1 mm of play on the outer side, to be shimmed with a pad |
| Neck connector (beige box) | Two clips on the shelf, to be spread to take it out |
| Distance sensor | 2 M2 screws on a mount screwed to the chassis: the chest comes off without unplugging it |
| Wheel motors | 3 self-tapping screws on the plate, two hooks and 2 M3 screws to the chassis. The wheel is driven by 13 ribs and held by 3 grub screws |
| Charger board | 4 M2.5 screws on 5 mm standoffs, which keep it away from the plastic; mount held by a peg and an M3 screw in the chassis |
| Harnesses | Cable ties in the slots of the chassis. The fan is clamped by its duct, 3 M3 screws in the shelf; the amplifier is glued and tied under the Pi header board |

In the head, each ear servo rests its two drilled tabs on a plate of the yoke, with 1 screw per tab. The skull is not screwed to the chassis: its tongue goes under the forehead and 2 M3 x 10 screws clamp it onto the mask. The two shells then enclose the head chassis. Against vibrations: brass inserts in the plastic, medium threadlocker only on metal-to-metal screws (it may crack some plastics), check of the screws after the first hour of driving.

## Wiring rules

- **Almost nothing is soldered between two modules.** Each link goes through a connector. Two exceptions, for lack of space: the screen wires on the head board and the amplifier wires on the Pi header board.
- **Keyed connectors, of different sizes.** Two neighbouring cables cannot be swapped.
- **Same mark at both ends** of each cable, and printed on the board.
- **A single connection area**: the row of connectors, facing the open chest.
- **Slack where things unplug**: about 5 cm in reserve, stored in a guide.
- **Ready-made cables** when they exist, to limit crimping.

The role of each pin is in [Circuit boards of the cat robot](electronics.md), and the cable list in the [wiring plan](wiring.md).

## To validate before printing the body

The removal of the shells, the hatch and the battery was checked in the 3D model, not on real parts.

- [ ] Test of the screwdriver access on the printed parts (simulated for the chassis, the board and the head)
- [ ] Version of the wheel motor (the wheel is drawn for the one in the July 2025 drawing, diameter 74.5 mm), tabs and shaft screws of the ear servos, magnet and lugs of the loudspeaker, to be read off the received parts; space for the servo connectors, to be checked
- [ ] USB-C breakout (drawn from the dimensions of the Pololu 2585), contacts, battery and exit of its wires: to be measured on the received parts
- [ ] Linkage and hip axles in printed plastic: play and strength under load, to be tested before the full assembly
- [ ] Back switch and button: clips, allowed plate thickness and lengths, to be read off the received parts
- [ ] Height of the holes and of the chip of the distance sensor, to be measured; mount of the expansion board (V2), drawn on the shelf, 2 M2.5 x 6 screws, to be checked with the real board
- [ ] Driving and shaking test, then check of the screws
- [ ] Battery and charging circuit, to be reviewed by a qualified person
