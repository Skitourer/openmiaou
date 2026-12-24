# Shopping list of the head

_Version of 24 December 2026_

The shops are European and the prices are in euros, French VAT included.

## Electronics: €376.85 excluding delivery

Prices read on 24 December 2026, all items were in stock (mains cord not checked again). Low stocks: amplifier (9), round screen (29). The body and the hardware have their own sections below.

| Seller | Component | Role | Qty | Unit price | Total |
| --- | --- | --- | --- | --- | --- |
| Kubii | [Raspberry Pi 5, 4 GB](https://www.kubii.com/fr/cartes-nano-ordinateurs/4106-1831-raspberry-pi-5-3272496315938.html) | Brain | 1 | €139.80 | €139.80 |
| Kubii | [27 W USB-C power supply](https://www.kubii.com/fr/alimentations/4107-1890-alimentation-raspberry-pi-27w-usb-c-3272496315761.html) | Powers the Pi | 1 | €12.90 | €12.90 |
| Kubii | [Official Pi 5 fan](https://www.kubii.com/fr/ventilateurs-dissipateurs-thermiques/4109-ventilateur-dissipateur-pour-raspberry-pi-5-5056561803357.html) | Cools the Pi | 1 | €6.00 | €6.00 |
| Kubii | [1.28 inch round screen](https://kubii.com/en/displays-supports/3242-128-round-lcd-screen-3272496305625.html) | Eyes | 2 | €14.95 | €29.90 |
| GoTronic | [12 MP camera SC0872](https://www.gotronic.fr/art-camera-12-mpx-sc0872-36588.htm) | Gaze | 1 | €35.90 | €35.90 |
| GoTronic | [30 cm ribbon for Pi 5](https://www.gotronic.fr/art-nappe-30-cm-csi-mipi-camera-sc1129-38455.htm) | Connects the camera | 1 | €2.95 | €2.95 |
| GoTronic | [XIAO ESP32-S3 Plus board](https://www.gotronic.fr/art-carte-xiao-esp32s3-plus-47626.htm) | Drives eyes, ears and touch | 1 | €9.50 | €9.50 |
| GoTronic | [FS90MG servo](https://www.gotronic.fr/art-servomoteur-fs90mg-36021.htm) | Ears | 2 | €7.20 | €14.40 |
| GoTronic | [I2S amplifier DFR0954](https://www.gotronic.fr/art-module-ampli-audio-i2s-dfr0954-35876.htm) | Voice | 1 | €6.50 | €6.50 |
| GoTronic | [Loudspeaker HP4028, 2 W](https://www.gotronic.fr/art-haut-parleur-hp4028-22391.htm) | Voice | 1 | €3.95 | €3.95 |
| GoTronic | [USB microphone ADA3367](https://www.gotronic.fr/art-microphone-dongle-usb-ada3367-33719.htm) | Listening | 1 | €6.90 | €6.90 |
| GoTronic | [12 V, 5 A adapter](https://www.gotronic.fr/art-adaptateur-gs6012-19953.htm) | Powers the neck servos | 1 | €25.60 | €25.60 |
| GoTronic | Mains cord IEC155, code 08695 | For the 12 V adapter | 1 | €6.90 | €6.90 |
| GoTronic | [32 GB microSD card](https://www.gotronic.fr/art-carte-microsd-32-gb-raspberry-pi-os-39627.htm) | Pi system | 1 | €22.95 | €22.95 |
| GoTronic | Feetech STS3215-C018 servo, 12 V, code 39201 | Neck and head | 2 | €23.90 | €47.80 |
| BerryBase | [Servo bus adapter](https://www.berrybase.de/en/waveshare-serial-bus-servo-adapter-board-253-st-sc-series-controller-for-robot-arm-hexapod) | Connects the servos to the Pi | 1 | €4.90 | €4.90 |

Per seller: Kubii €188.60, GoTronic €183.35, BerryBase €4.90. At GoTronic, delivery to a pick-up point is free from €120.

## Hardware and small supplies

The screws, inserts, standoffs and cables are counted in "Mechanics and cables", with the share of the head. Only what is specific to the stand remains here.

- [ ] Pi header board and head board, to be manufactured with their components (no quote yet, not included in the total)
- [ ] Rubber feet and about 500 g of steel washers, to weigh down the stand
- [ ] PETG filament, in the colour of your choice

## Good to know before ordering

- **Boards.** Measure the received screens, amplifier and XIAO before starting manufacture. The files are described in [Circuit boards of the cat robot](electronics.md).
- **Neck servos.** The [STS3215-C018](https://www.gotronic.fr/art-servo-serie-360-deg-12v-48041.htm) is available again (180 in stock). It is the 30 kg.cm version planned at the start, the same as for the legs and the tail. It is slower than the HS version (45 revolutions per minute), which is enough for a head movement.
- **Servo accessories.** Each servo comes with a 15 cm cord, 2 horns and their screws. The head needs 3 round 20 mm horns with 4 M3 holes: there will be 4. Their diameter and holes are to be measured on receipt.
- **Right voltage.** There is a 7.4 V version of the ST3215: do not take it, the supply is 12 V.
- **12 V plug.** GoTronic does not state the polarity of the adapter. Measure it with a multimeter before the first connection. Its 5 A are enough if the program limits the servo torque to about 50%.
- **Possible savings.** A 32 GB microSD card or a 12 V supply of 4 A or more that you already own saves up to €55.
- **If the shape changes.** These components remain valid: only the printed parts would move.

The battery, the USB-C connector and the distance sensor are in "Shopping list of the body".

# Shopping list of the body

About €312 excluding delivery, hardware and manufactured boards, in addition to the head. Prices with VAT read on 24 December 2026. Two modules are out of stock at GoTronic, and the battery needs an answer from the seller.

## Battery and charging

| Component | Seller | Qty | Unit price | Total | Status |
| --- | --- | --- | --- | --- | --- |
| [Keeppower 3S1P 18650 pack, 4000 mAh, with protection and wires](https://www.lipo24.de/en/products/keeppower-3s1p-18650-4000mah-10-8v-11-1v-li-ion-akkupack-mit-bms-schutz-mit-kabelanschluss) | lipo24 | 1 | €21.90 | €21.90 | Available, delivery to France to be confirmed |
| [USB-C breakout, code 49067](https://www.gotronic.fr/art-platine-a-connecteur-usb-type-c-2-0-31137.htm) | GoTronic | 1 | €4.95 | €4.95 | 16 in stock |
| [Temperature probe 103AT-2](https://www.digikey.fr/fr/products/detail/semitec-usa-corp/103AT-2/16579059) | DigiKey | 1 | €0.74 | €0.74 | In stock, wires to be extended |
| [7.5 A mini fuses, set of 3](https://www.norauto.fr/p/3-mini-fusibles-a-broches-7-5-a-2276394.html) | Norauto | 1 | €1.99 | €1.99 | Also plan the in-line fuse holder, with AWG 16 wire |
| XT30 connectors: 2 female (48810) and 1 male (48811) | GoTronic | 3 | €0.85 and €0.95 | €2.65 | In stock |

### Why this pack

It measures 70.1 x 55.5 x 19.2 mm and weighs 146 g. The 3D model is drawn for it: frame opening of 71.4 x 57 mm, hatch of 76 x 59 mm. All the protected packs found are about 70 mm long.

The robot needs up to 5.6 A continuous. [akkuteile.de](https://www.akkuteile.de/keeppower-3s1p-18650-4000mah-10-8v-11-1v-li-ion-akkupack-mit-bms-schutz-mit-kabelanschluss_12150_3866) states 8 A for this pack, another seller (illumn) only 4 A. At 4 A, it would not be suitable.

Questions for the seller:

- [ ] Written confirmation of 8 A continuous, otherwise do not take this pack
- [ ] IEC 62133-2 and UN 38.3 reports for this exact pack
- [ ] Does the protection balance the three cells, and does their datasheet allow a cut-off at 2.5 V?
- [ ] Gauge of the output wires (AWG 16 requested), and the end of the pack they come out of

The protection cuts off at 7.5 V, or 2.5 V per cell, slightly below the 2.7 V requested. The robot stops earlier, at 9.6 V, but this point remains to be validated. The choice of the pack is part of the review by a qualified person.

**Fallback**: the [3S 3500 mAh pack from Robot-Maker](https://www.robot-maker.com/shop/alimentation/434-batterie-lithium-ion-3s-3500mah-avec-bms-434.html), sold in France, 10 A, €30, on order. At 60 mm wide, it would require enlarging the hatch and the shell too.

### USB-C connector

The chosen model is the [Pololu 2585](https://eu.robotshop.com/products/pololu-usb-20-type-c-connector-breakout-board): two M2 screw holes and the two 5.1 kΩ resistors already fitted. It costs €5.60 at RobotShop, which only has 2 left. The GoTronic breakout has almost the same dimensions and seems to be the same, but the page does not say so. On receipt, measure 5.1 kΩ between CC1 and ground, then between CC2 and ground. Without these resistors, a USB-C charger supplies nothing.

## Motors, sensors and control

| Component | Role | Seller | Qty | Unit price | Total | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [DDSM210 motor](https://www.laskakit.cz/en/waveshare-ddsm210-direct-drive-servo-motor-0-25nm/) | Wheels | LaskaKit | 2 | €32.61 | €65.22 | 12 in stock, delivery to France to be confirmed |
| [STS3215-C018 servo, 12 V, code 39201](https://www.gotronic.fr/art-servo-serie-360-deg-12v-48041.htm) | 2 legs, tail, tilt | GoTronic | 4 | €23.90 | €95.60 | 180 in stock |
| [VL53L5CX sensor, Pololu 3417, code 37825](https://www.gotronic.fr/art-capteur-de-distance-vl53l5cx-3417-35488.htm) | Distance | GoTronic | 1 | €28.30 | €28.30 | 10 in stock (was €21.50) |
| [LSM6DSO module, Pololu 2798, code 38086](https://www.gotronic.fr/art-module-6-dof-lsm6dso-2798-36226.htm) | Balance | GoTronic | 1 | €23.50 | €23.50 | **Out of stock**, on order at RobotShop for €22.56 |
| [D24V50F5 regulator, Pololu 2851, code 34724](https://www.gotronic.fr/art-regulateur-5-v-d24v50f5-25330.htm) | 5 V of the robot | GoTronic | 1 | €37.40 | €37.40 | **Out of stock**, €44.29 at RobotShop (stock to be checked) |
| [RP2350-Zero](https://www.berrybase.at/en/waveshare-rp2350-zero-dual-core-arm-cortex-m33-hazard-3-risc-v-520kb-sram-4mb-flash-usb-c) | Body control | BerryBase | 1 | €5.90 | €5.90 | More than 100 in stock |
| R1933A switch | On/off | GoTronic | 1 | €0.90 | €0.90 | In stock |
| R1381B push button | Clean shutdown | GoTronic | 1 | €1.50 | €1.50 | In stock |
| WS2812 LED strip, 2 m, code 03942 (white) or 03943 (black) | Collar | GoTronic | 1 | €19.60 | €19.60 | About 27 cm used, width to be checked |
| [Ø6 x 3 mm magnet, code 06172](https://www.gotronic.fr/art-aimant-neodyme-6x3mm-47659.htm) | Connector holder, 4 stacked to make 12 mm | GoTronic | 4 | €0.50 | €2.00 | In stock |

## Good to know

- **Total of €312.15.** It counts the two out-of-stock modules at their GoTronic price. The fuse holder is not included: its price could not be read.
- **Motors.** Ask for the July 2025 version, with a 74.5 mm tyre: the 3D model is drawn for it, and an older version is still in circulation.
- **Pololu modules.** The boards are drawn for these two exact references. Do not replace them with an equivalent.
- **Manufactured boards.** Front body board, rear body board and charger board: no quote yet. Their small components are assembled by the manufacturer. The Pololu modules and the RP2350-Zero are to be bought separately and soldered.
- **Servos.** Take the 12 V version, not the 7.4 V one.

# Mechanics and cables

About €155 by estimate, filament not included, for the whole robot and the head stand. The quantities come from the 3D model, screw by screw. The "Head and stand" column gives the share to buy if you start with the head.

## Inserts, screws and nuts

| Part | Total | Head and stand | To buy |
| --- | --- | --- | --- |
| Brass heat-set insert M3 x 5.7 (4.0 mm hole) | 45 | 15 | [ruthex, pack of 100, €8.99](https://www.reichelt.com/de/en/shop/product/3d_printing_threaded_inserts_m3x5_7_pack_of_100-332213) |
| M3 x 6 cap-head screw | 28 | 10 | 40 |
| M3 x 8 cap-head screw | 19 | 10 | 30 |
| M3 x 10 cap-head screw | 20 | 6 | 30 |
| M3 x 12 cap-head screw | 3 | 0 | 10 |
| M3 x 16 cap-head screw (fan) | 5 | 3 | 10 |
| M3 x 8 button-head screw (hip axles) | 5 | 0 | 10 |
| M3 x 10 button-head screw | 1 | 0 | 10 |
| M3 x 8 countersunk screw (standoffs) | 4 | 4 | 10 |
| M3 x 10 countersunk screw (leg clamps) | 4 | 0 | 10 |
| M3 x 25 grub screw (wheels) | 6 | 0 | 10 |
| M3 nut | 2 | 0 | 10, GoTronic 11523, €0.20 |
| M2.5 x 6 cap-head screw | 6 | 4 | 10 |
| M2.5 x 8 cap-head screw | 6 | 0 | 10 |
| M2.5 x 10 cap-head screw | 4 | 2 | 10 |
| M2.5 x 8 button-head screw (face) | 2 | 2 | 10 |
| Self-tapping screw for plastic 2.5 x 10 (motors) | 6 | 0 | 10, seller to be found |
| M2 x 5 cap-head screw | 2 | 0 | 10 |
| M2 x 6 cap-head screw | 23 | 18 | 30 |
| M2 x 8 cap-head screw | 2 | 0 | 10 |

Allow about €85 in small bags at vis-express.fr: €4.44 for 10 and €5.40 for 30 stainless M3 x 8 screws, with free pick-up point delivery from €59. An M2, M2.5 and M3 assortment may reduce the bill, if its lengths and heads match the table. The screws of the ear servos normally come with them.

## Other mechanical parts

| Part | Qty | Where and how much |
| --- | --- | --- |
| [Sunon MF30100V2-1000U-A99 fan](https://www.digikey.com/en/products/detail/sunon-fans/MF30100V2-1000U-A99/10441404), 30 x 30 x 10 mm, 5 V, about 8 m³/h | 1 | DigiKey, $12.63, 362 in stock. The V3 blows half as much: to be avoided |
| M3 brass standoffs to make 45 mm: one 30 mm female-female and one 15 mm male-female, screwed end to end with threadlocker | 4 of each | Audiophonics, by 10: [30 mm](https://www.audiophonics.fr/fr/visserie-entretoises/entretoises-laiton-nickele-femelle-femelle-m3x30mm-x10-p-7229.html) at €2.20 (page of 3 December, "on order") and [15 mm](https://www.audiophonics.fr/fr/visserie-entretoises/entretoises-laiton-male-femelle-m3x15-6mm-x10-p-10235.html) at €1.50, available. Width across flats not stated: 5.5 mm expected, to be measured |
| Plain metal bushing, 6 mm outside, 3.2 mm inside, 5 mm long | 1 | RS 224-0455, stainless steel, to be checked: an M3 screw must pass through the hole. For the tests, print it upright in PETG, solid |
| Large M3 washer, 9 mm diameter, 0.8 mm thick | 2 | GoTronic 11526, €0.30 for 10, diameter to be checked |
| 1.2 mm brass sheet, for 3 contacts of 12.6 x 5.4 mm | 1 small plate | DIY or model shop |
| PETG filament | about 1 kg | GoTronic 45620, black, €29.90, if your stock is not enough |
| V-0 flame-retardant filament, for the battery compartment | 1 spool | [Prusament PETG V0](https://www.prusa3d.com/fr/produit/prusament-petg-v0-jet-black-1kg/), $46.74 |
| Flexible TPU 95A filament, for the tyres | 110 g | A small spool |
| Medium threadlocker, epoxy glue, 1 mm foam (battery) | 1 of each | DIY shop |
| Hex keys of 1.3, 1.5, 2 and 2.5 mm | 1 of each | If you do not have them |

## Cables

The lengths come from the wiring plan. All are cables with two female connectors, unless stated otherwise.

| Link | Connector | Length |
| --- | --- | --- |
| Pi to head board | JST PH, 4 pins | 300 mm |
| Pi to body board | JST PH, 10 pins | 150 mm |
| Charging module | JST PH, 6 pins | 150 mm |
| Distance sensor | JST PH, 6 pins, board side only | 80 mm |
| Switch and button | JST PH, 5 pins, board side only | 350 mm |
| USB-C and charging contacts | JST PH, 4 pins, board side only | 50 mm |
| Light collar | JST PH, 3 pins, board side only | 270 mm |
| Head and back touch | JST PH, 2 pins, board side only | 80 and 250 mm |
| Fan | JST PH, 2 pins, board side only | 80 mm |
| Battery probe | JST ZH, 2 pins, board side only | GoTronic 38356, €1.10 for 2 |
| Wheel motors | JST ZH, 4 pins | Supplied with the motors, to be checked |
| Servos | Molex 5264, 3 pins | 15 cm supplied, 20 cm optional: GoTronic 39216, €0.80 |

Allow about €25. Cables with a single connector are made by cutting a ready-made cord, for example GoTronic 48916 to 48918 (15 cm, €2.20), then soldering. For those with two connectors, such as the 10-pin ones, [MKTechnic](https://mktechnic.com/product/jst-ph-cable-double-ended-2-0mm-pitch-female-wire-leads/) sells them from 10 to 50 cm. Check the wire order with a multimeter before connecting: a reversed version exists.

Small supplies at GoTronic:

- [ ] Cable ties of 2.5 x 100 mm, code 11845, €1.30 for 100
- [ ] Heat-shrink tubing, code 08841, €1.20
- [ ] 5 mm adhesive copper tape, code 12619, €5.95 (to be laid in adjoining strips)
- [ ] Flexible wire AWG 16 (battery), 22 and 28

## What the estimate counts

Inserts €9, screws €85, fan €12, standoffs and bushing €10, cables €25, small supplies and wire €14. Only the inserts, the standoffs, the fan and part of the small supplies are based on a price that was read.
