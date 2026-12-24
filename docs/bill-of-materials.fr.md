# Liste de commande de la tête

_Version du 24 décembre 2026_

## Électronique : 376,85 € hors livraison

Prix TTC relevés le 24 décembre 2026, tous les articles étaient en stock (cordon secteur non revérifié). Stocks bas : ampli (9), écran rond (29). Le corps et la visserie ont chacun leur onglet.

| Vendeur | Composant | Rôle | Qté | Prix unitaire | Total |
| --- | --- | --- | --- | --- | --- |
| Kubii | [Raspberry Pi 5, 4 Go](https://www.kubii.com/fr/cartes-nano-ordinateurs/4106-1831-raspberry-pi-5-3272496315938.html) | Cerveau | 1 | 139,80 € | 139,80 € |
| Kubii | [Alimentation 27 W USB-C](https://www.kubii.com/fr/alimentations/4107-1890-alimentation-raspberry-pi-27w-usb-c-3272496315761.html) | Alimente le Pi | 1 | 12,90 € | 12,90 € |
| Kubii | [Ventilateur officiel du Pi 5](https://www.kubii.com/fr/ventilateurs-dissipateurs-thermiques/4109-ventilateur-dissipateur-pour-raspberry-pi-5-5056561803357.html) | Refroidit le Pi | 1 | 6,00 € | 6,00 € |
| Kubii | [Écran rond 1,28 pouce](https://kubii.com/en/displays-supports/3242-128-round-lcd-screen-3272496305625.html) | Yeux | 2 | 14,95 € | 29,90 € |
| GoTronic | [Caméra 12 Mpx SC0872](https://www.gotronic.fr/art-camera-12-mpx-sc0872-36588.htm) | Regard | 1 | 35,90 € | 35,90 € |
| GoTronic | [Nappe 30 cm pour Pi 5](https://www.gotronic.fr/art-nappe-30-cm-csi-mipi-camera-sc1129-38455.htm) | Relie la caméra | 1 | 2,95 € | 2,95 € |
| GoTronic | [Carte XIAO ESP32-S3 Plus](https://www.gotronic.fr/art-carte-xiao-esp32s3-plus-47626.htm) | Pilote yeux, oreilles et toucher | 1 | 9,50 € | 9,50 € |
| GoTronic | [Servo FS90MG](https://www.gotronic.fr/art-servomoteur-fs90mg-36021.htm) | Oreilles | 2 | 7,20 € | 14,40 € |
| GoTronic | [Ampli I2S DFR0954](https://www.gotronic.fr/art-module-ampli-audio-i2s-dfr0954-35876.htm) | Voix | 1 | 6,50 € | 6,50 € |
| GoTronic | [Haut-parleur HP4028, 2 W](https://www.gotronic.fr/art-haut-parleur-hp4028-22391.htm) | Voix | 1 | 3,95 € | 3,95 € |
| GoTronic | [Micro USB ADA3367](https://www.gotronic.fr/art-microphone-dongle-usb-ada3367-33719.htm) | Écoute | 1 | 6,90 € | 6,90 € |
| GoTronic | [Adaptateur 12 V, 5 A](https://www.gotronic.fr/art-adaptateur-gs6012-19953.htm) | Alimente les servos du cou | 1 | 25,60 € | 25,60 € |
| GoTronic | Cordon secteur IEC155, code 08695 | Pour l’adaptateur 12 V | 1 | 6,90 € | 6,90 € |
| GoTronic | [Carte microSD 32 Go](https://www.gotronic.fr/art-carte-microsd-32-gb-raspberry-pi-os-39627.htm) | Système du Pi | 1 | 22,95 € | 22,95 € |
| GoTronic | Servo Feetech STS3215-C018, 12 V, code 39201 | Cou et tête | 2 | 23,90 € | 47,80 € |
| BerryBase | [Adaptateur de bus servo](https://www.berrybase.de/en/waveshare-serial-bus-servo-adapter-board-253-st-sc-series-controller-for-robot-arm-hexapod) | Relie les servos au Pi | 1 | 4,90 € | 4,90 € |

Par vendeur : Kubii 188,60 €, GoTronic 183,35 €, BerryBase 4,90 €. Chez GoTronic, la livraison en point relais est gratuite dès 120 €.

## Visserie et petit matériel

Les vis, inserts, entretoises et câbles sont comptés dans l’onglet « Mécanique et câbles », avec la part de la tête. Il reste ici ce qui est propre au socle.

- [ ] Réglette du Pi et carte de tête, à faire fabriquer avec leurs composants (devis non fait, non compris dans le total)
- [ ] Patins en caoutchouc et environ 500 g de rondelles en acier, pour lester le socle
- [ ] Filament PETG, dans la couleur que tu veux

## À savoir avant de valider

- **Cartes.** Mesurer les écrans, l’ampli et le XIAO reçus avant de lancer la fabrication. Les fichiers sont décrits dans [Cartes électroniques du robot chat](electronics.fr.md).
- **Servos du cou.** Le [STS3215-C018](https://www.gotronic.fr/art-servo-serie-360-deg-12v-48041.htm) est de nouveau disponible (180 en stock). C’est la version 30 kg.cm prévue au départ, la même que pour les pattes et la queue. Il est plus lent que la version HS (45 tours par minute), ce qui suffit pour un mouvement de tête.
- **Accessoires des servos.** Chaque servo est livré avec un cordon de 15 cm, 2 palonniers et leurs vis. La tête demande 3 palonniers ronds de 20 mm à 4 trous M3 : il y en aura 4. Leur diamètre et leurs trous sont à mesurer à la réception.
- **Bonne tension.** Il existe une version 7,4 V du ST3215 : ne pas la prendre, l’alimentation est en 12 V.
- **Prise 12 V.** GoTronic n’indique pas la polarité de l’adaptateur. À mesurer au multimètre avant le premier branchement. Ses 5 A suffisent si le programme limite le couple des servos à environ 50 %.
- **Économies possibles.** Une microSD de 32 Go ou un chargeur 12 V de 4 A ou plus que tu as déjà évitent jusqu’à 55 €.
- **Si la forme change.** Ces composants restent valables : seules les pièces imprimées bougeraient.

La batterie, la prise USB-C et le capteur de distance sont dans l’onglet « Corps ».

# Liste d’achat du corps

Environ 312 € hors livraison, visserie et cartes fabriquées, en plus de la tête. Prix TTC relevés le 24 décembre 2026. Deux modules sont en rupture chez GoTronic, et la batterie demande une réponse du vendeur.

## Batterie et charge

| Composant | Vendeur | Qté | Prix unitaire | Total | État |
| --- | --- | --- | --- | --- | --- |
| [Pack Keeppower 3S1P 18650, 4000 mAh, avec protection et fils](https://www.lipo24.de/en/products/keeppower-3s1p-18650-4000mah-10-8v-11-1v-li-ion-akkupack-mit-bms-schutz-mit-kabelanschluss) | lipo24 | 1 | 21,90 € | 21,90 € | Disponible, livraison en France à confirmer |
| [Platine USB-C, code 49067](https://www.gotronic.fr/art-platine-a-connecteur-usb-type-c-2-0-31137.htm) | GoTronic | 1 | 4,95 € | 4,95 € | 16 en stock |
| [Sonde de température 103AT-2](https://www.digikey.fr/fr/products/detail/semitec-usa-corp/103AT-2/16579059) | DigiKey | 1 | 0,74 € | 0,74 € | En stock, fils à rallonger |
| [Fusibles mini 7,5 A, les 3](https://www.norauto.fr/p/3-mini-fusibles-a-broches-7-5-a-2276394.html) | Norauto | 1 | 1,99 € | 1,99 € | Prévoir aussi le porte-fusible en ligne, avec fil AWG 16 |
| Connecteurs XT30 : 2 femelles (48810) et 1 mâle (48811) | GoTronic | 3 | 0,85 € et 0,95 € | 2,65 € | En stock |

### Pourquoi ce pack

Il mesure 70,1 x 55,5 x 19,2 mm et pèse 146 g. Le modèle 3D est dessiné pour lui : ouverture du cadre de 71,4 x 57 mm, trappe de 76 x 59 mm. Tous les packs protégés trouvés font environ 70 mm de long.

Le robot demande jusqu’à 5,6 A en continu. [akkuteile.de](https://www.akkuteile.de/keeppower-3s1p-18650-4000mah-10-8v-11-1v-li-ion-akkupack-mit-bms-schutz-mit-kabelanschluss_12150_3866) annonce 8 A pour ce pack, un autre vendeur (illumn) seulement 4 A. À 4 A, il ne conviendrait pas.

Questions à poser au vendeur :

- [ ] Confirmation écrite de 8 A en continu, sinon ne pas prendre ce pack
- [ ] Rapports IEC 62133-2 et UN 38.3 de ce pack précis
- [ ] La protection équilibre-t-elle les trois cellules, et leur notice permet-elle une coupure à 2,5 V ?
- [ ] Section des fils de sortie (AWG 16 demandé), et bout du pack d’où ils sortent

La protection coupe à 7,5 V, soit 2,5 V par cellule, un peu sous les 2,7 V demandés. Le robot s’arrête avant, à 9,6 V, mais ce point reste à valider. Le choix du pack fait partie de la relecture par une personne qualifiée.

**Solution de repli** : le [pack 3S 3500 mAh de Robot-Maker](https://www.robot-maker.com/shop/alimentation/434-batterie-lithium-ion-3s-3500mah-avec-bms-434.html), vendu en France, 10 A, 30 €, sur commande. Avec 60 mm de large, il obligerait à agrandir aussi la trappe et la coque.

### Prise USB-C

Le modèle retenu est la [Pololu 2585](https://eu.robotshop.com/products/pololu-usb-20-type-c-connector-breakout-board) : deux trous de vis M2 et les deux résistances de 5,1 kΩ déjà montées. Elle coûte 5,60 € chez RobotShop, qui n’en a plus que 2. La platine GoTronic a presque les mêmes dimensions et semble être la même, mais la page ne le dit pas. À la réception, mesurer 5,1 kΩ entre CC1 et la masse, puis entre CC2 et la masse. Sans ces résistances, un chargeur USB-C ne fournit rien.

## Moteurs, capteurs et commande

| Composant | Rôle | Vendeur | Qté | Prix unitaire | Total | État |
| --- | --- | --- | --- | --- | --- | --- |
| [Moteur DDSM210](https://www.laskakit.cz/en/waveshare-ddsm210-direct-drive-servo-motor-0-25nm/) | Roues | LaskaKit | 2 | 32,61 € | 65,22 € | 12 en stock, livraison en France à confirmer |
| [Servo STS3215-C018, 12 V, code 39201](https://www.gotronic.fr/art-servo-serie-360-deg-12v-48041.htm) | 2 pattes, queue, bascule | GoTronic | 4 | 23,90 € | 95,60 € | 180 en stock |
| [Capteur VL53L5CX, Pololu 3417, code 37825](https://www.gotronic.fr/art-capteur-de-distance-vl53l5cx-3417-35488.htm) | Distance | GoTronic | 1 | 28,30 € | 28,30 € | 10 en stock (était à 21,50 €) |
| [Module LSM6DSO, Pololu 2798, code 38086](https://www.gotronic.fr/art-module-6-dof-lsm6dso-2798-36226.htm) | Équilibre | GoTronic | 1 | 23,50 € | 23,50 € | **Rupture**, sur commande chez RobotShop à 22,56 € |
| [Régulateur D24V50F5, Pololu 2851, code 34724](https://www.gotronic.fr/art-regulateur-5-v-d24v50f5-25330.htm) | 5 V du robot | GoTronic | 1 | 37,40 € | 37,40 € | **Rupture**, 44,29 € chez RobotShop (stock à vérifier) |
| [RP2350-Zero](https://www.berrybase.at/en/waveshare-rp2350-zero-dual-core-arm-cortex-m33-hazard-3-risc-v-520kb-sram-4mb-flash-usb-c) | Commande du corps | BerryBase | 1 | 5,90 € | 5,90 € | Plus de 100 en stock |
| Interrupteur R1933A | Marche/arrêt | GoTronic | 1 | 0,90 € | 0,90 € | En stock |
| Poussoir R1381B | Arrêt propre | GoTronic | 1 | 1,50 € | 1,50 € | En stock |
| Ruban LED WS2812, 2 m, code 03942 (blanc) ou 03943 (noir) | Collier | GoTronic | 1 | 19,60 € | 19,60 € | Environ 27 cm utilisés, largeur à vérifier |
| [Aimant Ø6 x 3 mm, code 06172](https://www.gotronic.fr/art-aimant-neodyme-6x3mm-47659.htm) | Porte-prises, 4 empilés pour faire 12 mm | GoTronic | 4 | 0,50 € | 2,00 € | En stock |

## À savoir

- **Total de 312,15 €.** Il compte les deux modules en rupture à leur prix GoTronic. Le porte-fusible n’y est pas : son prix n’a pas pu être lu.
- **Moteurs.** Demander la version de juillet 2025, à pneu de 74,5 mm : le modèle 3D est dessiné pour elle, et une version plus ancienne circule encore.
- **Modules Pololu.** Les cartes sont dessinées pour ces deux références exactes. Ne pas les remplacer par un équivalent.
- **Cartes fabriquées.** Carte maison avant, carte maison arrière et carte de charge : devis non fait. Leurs petits composants sont montés par le fabricant. Les modules Pololu et le RP2350-Zero sont à acheter à part et à souder.
- **Servos.** Prendre la version 12 V, pas la 7,4 V.

# Mécanique et câbles

Environ 155 € par estimation, filament non compris, pour tout le robot et le socle de la tête. Les quantités viennent du modèle 3D, vis par vis. Les colonnes « Tête et socle » donnent la part à acheter si tu commences par la tête.

## Inserts, vis et écrous

| Pièce | Total | Tête et socle | À acheter |
| --- | --- | --- | --- |
| Insert laiton M3 x 5,7 à chaud (trou de 4,0 mm) | 45 | 15 | [ruthex, lot de 100, 8,99 €](https://www.reichelt.com/de/en/shop/product/3d_printing_threaded_inserts_m3x5_7_pack_of_100-332213) |
| Vis M3 x 6 cylindrique | 28 | 10 | 40 |
| Vis M3 x 8 cylindrique | 19 | 10 | 30 |
| Vis M3 x 10 cylindrique | 20 | 6 | 30 |
| Vis M3 x 12 cylindrique | 3 | 0 | 10 |
| Vis M3 x 16 cylindrique (ventilateur) | 5 | 3 | 10 |
| Vis M3 x 8 bombée (axes de hanche) | 5 | 0 | 10 |
| Vis M3 x 10 bombée | 1 | 0 | 10 |
| Vis M3 x 8 fraisée (entretoises) | 4 | 4 | 10 |
| Vis M3 x 10 fraisée (brides de pattes) | 4 | 0 | 10 |
| Vis M3 x 25 sans tête (roues) | 6 | 0 | 10 |
| Écrou M3 | 2 | 0 | 10, GoTronic 11523, 0,20 € |
| Vis M2,5 x 6 cylindrique | 6 | 4 | 10 |
| Vis M2,5 x 8 cylindrique | 6 | 0 | 10 |
| Vis M2,5 x 10 cylindrique | 4 | 2 | 10 |
| Vis M2,5 x 8 bombée (visage) | 2 | 2 | 10 |
| Vis autotaraudeuse pour plastique 2,5 x 10 (moteurs) | 6 | 0 | 10, vendeur à trouver |
| Vis M2 x 5 cylindrique | 2 | 0 | 10 |
| Vis M2 x 6 cylindrique | 23 | 18 | 30 |
| Vis M2 x 8 cylindrique | 2 | 0 | 10 |

Compter environ 85 € en petits sachets chez vis-express.fr : 4,44 € les 10 et 5,40 € les 30 pour des M3 x 8 en inox, et port offert en relais dès 59 €. Un coffret M2, M2,5 et M3 peut réduire la note, si ses longueurs et ses têtes correspondent au tableau. Les vis des servos d’oreilles sont normalement livrées avec eux.

## Autres pièces mécaniques

| Pièce | Qté | Où et combien |
| --- | --- | --- |
| [Ventilateur Sunon MF30100V2-1000U-A99](https://www.digikey.com/en/products/detail/sunon-fans/MF30100V2-1000U-A99/10441404), 30 x 30 x 10 mm, 5 V, environ 8 m³/h | 1 | DigiKey, 12,63 $, 362 en stock. Le V3 souffle moitié moins : à éviter |
| Entretoises laiton M3 pour faire 45 mm : une de 30 mm femelle-femelle et une de 15 mm mâle-femelle, vissées bout à bout avec du frein-filet | 4 de chaque | Audiophonics, par 10 : [30 mm](https://www.audiophonics.fr/fr/visserie-entretoises/entretoises-laiton-nickele-femelle-femelle-m3x30mm-x10-p-7229.html) à 2,20 € (page du 3 décembre, « sur commande ») et [15 mm](https://www.audiophonics.fr/fr/visserie-entretoises/entretoises-laiton-male-femelle-m3x15-6mm-x10-p-10235.html) à 1,50 €, disponible. Largeur sur plats non indiquée : 5,5 mm attendus, à mesurer |
| Bague lisse en métal, 6 mm extérieur, 3,2 mm intérieur, 5 mm de long | 1 | RS 224-0455, en inox, à vérifier : une vis M3 doit passer dans le trou. Pour les essais, l’imprimer debout en PETG, pleine |
| Rondelle large M3, 9 mm de diamètre, 0,8 mm d’épaisseur | 2 | GoTronic 11526, 0,30 € les 10, diamètre à vérifier |
| Tôle de laiton de 1,2 mm, pour 3 contacts de 12,6 x 5,4 mm | 1 petite plaque | Magasin de bricolage ou de modélisme |
| Filament PETG | environ 1 kg | GoTronic 45620, noir, 29,90 €, si ton stock ne suffit pas |
| Filament ignifugé V-0, pour le compartiment de la batterie | 1 bobine | [Prusament PETG V0](https://www.prusa3d.com/fr/produit/prusament-petg-v0-jet-black-1kg/), 46,74 $ |
| Filament souple TPU 95A, pour les pneus | 110 g | Une petite bobine |
| Frein-filet moyen, colle époxy, mousse de 1 mm (batterie) | 1 de chaque | Magasin de bricolage |
| Clés six pans de 1,3, 1,5, 2 et 2,5 mm | 1 de chaque | Si tu ne les as pas |

## Câbles

Les longueurs viennent du plan de câblage. Tous sont des câbles à deux prises femelles, sauf indication.

| Liaison | Prise | Longueur |
| --- | --- | --- |
| Pi vers carte de tête | JST PH, 4 broches | 300 mm |
| Pi vers carte maison | JST PH, 10 broches | 150 mm |
| Module de charge | JST PH, 6 broches | 150 mm |
| Capteur de distance | JST PH, 6 broches, côté carte seulement | 80 mm |
| Interrupteur et bouton | JST PH, 5 broches, côté carte seulement | 350 mm |
| USB-C et contacts de recharge | JST PH, 4 broches, côté carte seulement | 50 mm |
| Collier lumineux | JST PH, 3 broches, côté carte seulement | 270 mm |
| Caresse de la tête et du dos | JST PH, 2 broches, côté carte seulement | 80 et 250 mm |
| Ventilateur | JST PH, 2 broches, côté carte seulement | 80 mm |
| Sonde de la batterie | JST ZH, 2 broches, côté carte seulement | GoTronic 38356, 1,10 € les 2 |
| Moteurs des roues | JST ZH, 4 broches | Fournis avec les moteurs, à vérifier |
| Servos | Molex 5264, 3 broches | 15 cm fournis, 20 cm en option : GoTronic 39216, 0,80 € |

Compter environ 25 €. Les câbles à une seule prise se font en coupant un cordon tout prêt, par exemple GoTronic 48916 à 48918 (15 cm, 2,20 €), puis en soudant. Pour ceux à deux prises, comme les 10 broches, [MKTechnic](https://mktechnic.com/product/jst-ph-cable-double-ended-2-0mm-pitch-female-wire-leads/) en vend de 10 à 50 cm. Vérifier le sens des fils au multimètre avant de brancher : une version inversée existe.

Petit matériel chez GoTronic :

- [ ] Colliers de 2,5 x 100 mm, code 11845, 1,30 € les 100
- [ ] Gaine thermorétractable, code 08841, 1,20 €
- [ ] Ruban de cuivre adhésif de 5 mm, code 12619, 5,95 € (à poser en bandes accolées)
- [ ] Fil souple AWG 16 (batterie), 22 et 28

## Ce que compte l’estimation

Inserts 9 €, vis 85 €, ventilateur 12 €, entretoises et bague 10 €, câbles 25 €, petit matériel et fil 14 €. Seuls les inserts, les entretoises, le ventilateur et une partie du petit matériel reposent sur un prix lu.
