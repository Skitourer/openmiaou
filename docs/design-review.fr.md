# Dossier de relecture des cartes électroniques

_Version du 23 décembre 2026_

**Ce dossier demande un avis sur 42 points avant fabrication d’un robot domestique à batterie lithium, utilisé près d’enfants.** Les points marqués ★ peuvent provoquer un échauffement, un feu ou un mouvement non voulu : ils passent en premier.

Les schémas sont au stade de projet. Rien n’est fabriqué ni mesuré. Les cinq cartes, charge comprise, ont été corrigées et recontrôlées le 23 décembre.

## Le robot en bref

C’est un robot chat de 35 cm et 3,5 kg, à deux roues motorisées. Il porte des servos (cou, pattes, queue), un Raspberry Pi 5 et une batterie lithium 3S. Il se recharge en 5 V, par USB-C ou par un socle.

| Élément | Valeur |
| --- | --- |
| Batterie | 3S, 9 à 12,6 V. Proposée : Keeppower 3S1P 18650, 4000 mAh, avec protection |
| Courant continu admis | 5,6 A, soit 75 % du fusible de 7,5 A |
| Roues, 2 x DDSM210 | 1,1 A nominal et 3,8 A bloquée, par roue |
| Servos STS3215-C018 | 2,7 A bloqué chacun, 14 V au plus selon un vendeur |
| Sortie 5 V, Pololu D24V50F5 | 5 A au plus |
| Charge | 5 V, 1 A en entrée au plus, environ 0,6 W de pertes |
| Température intérieure prise pour les calculs | 45 °C |
| Surface touchée | 45 °C au plus |

Le chemin du courant est : batterie, fusible, interrupteur électronique (Q1 et Q2), puis deux branches. L’une alimente le module 5 V. L’autre passe par la coupure des moteurs (Q3), puis par une seconde coupure réservée aux roues (Q7 et Q10, dos à dos). Toute cette puissance est sur la carte avant.

## Conceptions existantes comparées

Aucune carte existante trouvée ne couvre tout le besoin. **La charge repartira de la conception de référence de Texas Instruments ; le reste garde nos schémas, alignés sur ceux de Waveshare.**

| Conception | Ce qu’elle apporte | Décision proposée |
| --- | --- | --- |
| [TIDA-050047](https://www.ti.com/tool/tida-050047), Texas Instruments | Chargeur BQ25798 pour 2 à 4 cellules, USB-C, schéma et fichiers de fabrication publiés | Reprendre le bloc de charge, en entrée 5 V simple |
| [UPS Module 3S](https://files.waveshare.com/wiki/UPS%20Module%203S/Ups01.pdf), Waveshare | Protection 3S (S-8254A), équilibrage, sortie 5 V. Mêmes transistors AO4407A que nous, montés par deux en parallèle | Servir de modèle. Trop grande (60 x 93 mm), charge en 12,6 V, pas de sonde de température sur le schéma |
| [DDSM Driver HAT (A)](<https://files.waveshare.com/wiki/DDSM-Driver-HAT-(A)/DDSM_Driver_HAT_(A)_Sch.pdf>), Waveshare | Pilote officiel de nos roues : liaison série en 5 V, condensateurs, protection contre les surtensions | Reprendre l’adaptation 5 V des signaux |
| [General Driver for Robots](https://files.waveshare.com/wiki/common/General_Driver_for_Robots.pdf), Waveshare | Robot 3S avec Raspberry Pi et mêmes servos | Reprendre la diode idéale entre le 5 V et le Pi |

Le BQ25798 répond à plusieurs exigences par construction : arrêt si la sonde de température manque, minuterie de sécurité, deux entrées isolées l’une de l’autre. Il impose une petite carte de charge à 4 couches et un montage en usine. La carte dessinée mesure 28 x 31 mm, comme l’emplacement prévu.

## Comment répondre

Pour chaque point, écrire « oui », « non » ou « à changer » dans la dernière colonne, avec une remarque si besoin. « Notre avis » donne notre position, pas une preuve.

## Batterie

| N° | À vérifier | Valeur prévue ou calculée | Notre avis | Avis du relecteur |
| --- | --- | --- | --- | --- |
| B1 ★ | Le pack fournit-il le courant nécessaire ? | 7,5 A en continu, 10 A en pointe | Non confirmé. Un vendeur du pack proposé annonce 8 A continus, un autre 4 A : insuffisant dans ce cas |  |
| B2 ★ | Le pack a-t-il sa propre protection : surcharge, décharge profonde, surintensité, court-circuit, équilibrage ? | Surcharge coupée entre 4,25 et 4,30 V par cellule, décharge entre 2,7 et 3,0 V | Partiel. Pack proposé : protections annoncées, mais décharge coupée à 2,5 V par cellule. Acceptable seulement si la notice des cellules le permet. Équilibrage non confirmé |  |
| B3 ★ | Les cellules et le pack ont-ils un rapport d’essai ? | IEC 62133-2 et UN 38.3 | Le fabricant annonce les deux. Rapports de ce pack à demander |  |
| B4 ★ | Le fusible protège-t-il les fils et les transistors ? | Lame 7,5 A, 32 V, à 50 mm au plus du plus | Conforme sur le papier |  |
| B5 ★ | Fil et prise supportent-ils le défaut le plus long que laisse passer le fusible ? | AWG 16 et XT30 | À confirmer : section des fils du pack inconnue |  |
| B6 | Le robot s’arrête-t-il proprement avant la coupure du pack ? | Alerte à 10,2 V, arrêt à 9,6 V, valeurs proposées | Conforme sur le papier : le pack proposé coupe à 7,5 V |  |
| B7 | Le pack est-il maintenu, sans arête ni vis contre lui, avec de la place s’il gonfle ? | Compartiment fermé, filament V-0 | À confirmer sur pièces |  |

## Charge

Ces points portent sur le BQ25798, repris de la conception de Texas Instruments.

| N° | À vérifier | Valeur prévue ou calculée | Notre avis | Avis du relecteur |
| --- | --- | --- | --- | --- |
| C1 ★ | Le chargeur est-il réglé pour 3 cellules, sans programme ? | Broche PROG à 13,7 kΩ : 12,6 V, 750 kHz | Conforme à la notice |  |
| C2 ★ | Le courant d’entrée est-il limité par une résistance, et pas seulement par le programme ? | R2 et R3 : environ 0,9 A, 1,0 A au plus. Sans cela, le chargeur peut demander jusqu’à 3 A | Conforme par calcul |  |
| C3 ★ | La charge s’arrête-t-elle si la batterie est trop froide, trop chaude, ou si la sonde manque ? | Arrêt à 0 et 45 °C, avec R4 à 9,31 kΩ, R5 à 432 kΩ et une sonde 103AT sur le pack | Conforme par calcul. En contrepartie, charge un peu moins complète dès 31 °C environ |  |
| C4 ★ | La minuterie laisse-t-elle finir la charge, sans la prolonger inutilement ? | 12 h, comptées à demi-vitesse quand l’entrée limite le courant, donc 24 h au plus. Environ 11,5 h pour 4 Ah | Conforme pour 4 Ah. Durée longue mais courant faible |  |
| C5 ★ | USB-C branché, les contacts du socle restent-ils sans tension, et inversement ? | Deux paires d’AO3400A dos à dos, Q1 et Q2, Q3 et Q4 | Conforme sur le schéma |  |
| C6 | Que se passe-t-il si le robot reste allumé en charge ? | Le Pi peut consommer plus que les 4,5 W reçus : charge très lente ou sans fin | Robot endormi pendant la charge, à valider |  |
| C7 ★ | La coque reste-t-elle sous 45 °C pendant la charge ? | 38 °C estimés avec 0,6 W de pertes | À mesurer |  |
| C8 | L’USB-C est-il protégé et reconnu comme simple consommateur 5 V ? | 5,1 kΩ sur CC1 et sur CC2, protection contre les surtensions | Surtensions : SMF5.0A sur chaque entrée. Prise proposée : Pololu 2585, avec ses deux résistances de 5,1 kΩ |  |
| C9 ★ | Le fil entre chargeur et batterie est-il protégé ? | F7 : 1,1 A à 23 °C, environ 0,9 A à 45 °C, pour environ 0,4 A de charge | Corrigé sur le schéma |  |

## Puissance et moteurs

| N° | À vérifier | Valeur prévue ou calculée | Notre avis | Avis du relecteur |
| --- | --- | --- | --- | --- |
| P1 ★ | Le transistor de puissance reste-t-il assez froid ? | AO4407A sur notre petite carte, 100 °C/W supposés : 100 °C à 5,6 A et 144 °C à 7,5 A, pour 150 °C au plus. AON6407 : 65 et 82 °C | Marge trop faible : AO4407A remplacé par AON6407 pour toute la puissance |  |
| P2 | La tension de grille est-elle suffisante à 9 V et limitée à 12,6 V ? | 6,1 à 8,5 V simulés, pour 25 V au plus | Conforme |  |
| P3 ★ | Le démarrage est-il assez progressif ? | 35 A simulés avant correction, 4 A après, avec 500 µF supposés | Corrigé sur le schéma, avec les valeurs simulées |  |
| P4 ★ | Le courant des roues poussées à la main est-il bloqué ? | Jusqu’à 18 V sur les servos avant correction, 0 V après, en simulation | Corrigé : Q7 et Q10 dos à dos |  |
| P5 ★ | Où va l’énergie du freinage si la protection du pack s’ouvre ? | Environ 2 J à 1,1 m/s, absorbés seulement par la diode SMBJ13A | **Avis demandé** : diode suffisante ou frein à résistance ? |  |
| P6 ★ | Un transistor bloqué fermé crée-t-il un danger ? | Q3 ou Q7 : l’autre coupure reste active. Q2 : l’interrupteur ne coupe plus, il faut débrancher la batterie | Acceptable à notre avis |  |
| P7 ★ | Les roues sont-elles coupées sans programme quand le chargeur est branché ? | Q9 force la commande à zéro, coupure en 45 ms environ | Conforme sur le schéma |  |
| P8 ★ | Chaque départ a-t-il un fusible adapté ? | Bourns MF-MSMF200/16X : 2 A à 23 °C, environ 1,7 A à 45 °C, 16 V au plus. Servo bloqué : 2,7 A. Relevage calculé : 1,7 A pour les deux pattes, au moins 1,5 A pour la queue | Avis demandé : garder 2 A partout ? Les pattes (F3) sont à la limite, mais quelques secondes seulement. Un modèle de 2,6 A ne coupe à coup sûr qu’à 5 A, trop pour le contact de 3 A de la prise J4. Si les essais montrent des coupures : un fusible et une prise par patte. Couple des servos limité par programme, en plus |  |
| P9 | Les diodes contre les surtensions protègent-elles vraiment les servos ? | SMBJ13A : conduit dès 14,4 V, 21,5 V sous fort courant. Servos : 14 V au plus | Ne protège que des pics courts |  |
| P10 ★ | Une batterie inversée est-elle sans conséquence ? | XT30 avec détrompeur, Q1 bloque côté robot. Le chargeur n’est pas protégé | À confirmer pour le chargeur |  |
| P11 | Les condensateurs ont-ils une marge de tension ? | C1 : 25 V pour 12,6 V. Céramiques côté batterie : X7R, 50 V | Corrigé dans la liste des composants |  |

## Alimentation 5 V et commandes

| N° | À vérifier | Valeur prévue ou calculée | Notre avis | Avis du relecteur |
| --- | --- | --- | --- | --- |
| L1 | Le 5 V arrive-t-il assez haut au Pi ? | Environ 4,65 V au pire à 4 A, avec le module à sa limite basse de 4,8 V | Marge faible, à mesurer |  |
| L2 ★ | Un chargeur branché par erreur sur le Pi renvoie-t-il du courant dans notre module 5 V ? | [Cas prévu par Raspberry Pi : diode idéale LM74700 et AON6354, environ 20 mV de chute](https://pip-assets.raspberrypi.com/categories/1215-raspberry-pi-hat/documents/RP-008281-DS-2-hat-plus-specification.pdf) | Corrigé sur le schéma |  |
| L3 | L’USB du RP2350 peut-il alimenter le robot depuis un ordinateur ? | Diode Schottky D8 entre le 5 V et le RP2350-Zero | Corrigé sur le schéma |  |
| L4 | Le bouton démarre-t-il et arrête-t-il proprement le Pi ? | HOLD maintient le 5 V, PI\_OFF demande l’arrêt | Conforme sur le schéma |  |
| L5 ★ | Les moteurs restent-ils coupés pendant un redémarrage du processeur ? | Rappels de 4,7 kΩ, valeur basse à cause d’un défaut connu du RP2350 A2 | Conforme sur le schéma |  |
| L6 ★ | Les moteurs s’arrêtent-ils si le programme se bloque ? | Chien de garde, moins d’une seconde | À programmer. **Avis demandé** : faut-il aussi un circuit ? |  |
| L7 | La liaison série des roues est-elle en 5 V ou en 3,3 V ? | Non écrit dans la notice. Le pilote officiel adapte en 5 V | Corrigé : 74AHCT1G125 et 1 kΩ à l’aller, 1 kΩ au retour |  |
| L8 | Le bus des servos passe-t-il proprement à 1 Mbit/s ? | 220 Ω en série, rappel de 10 kΩ à 3,3 V | À vérifier à l’oscilloscope |  |
| L9 | Les mesures de tension alimentent-elles le RP2350 éteint ? | Environ 0,1 mA par la diode interne de l’entrée | Acceptable, à mesurer : moins de 0,5 V sur le 3,3 V |  |
| L10 | Les petits transistors sont-ils bien commandés ? | 2,7 V de grille, 1,5 V de seuil au plus, environ 1 mA | Conforme, ventilateur corrigé (AO3400A) |  |

## Tracé, liaisons et fabrication

| N° | À vérifier | Valeur prévue ou calculée | Notre avis | Avis du relecteur |
| --- | --- | --- | --- | --- |
| T1 | Isolements, perçages et distances au bord | Au moins 0,16 mm entre pistes, 0,125 mm demandé par AISLER | Conforme. À faire par le relecteur : comparer l’empreinte du BQ25798 (bibliothèque KiCad, RQM0029A) au dessin coté de Texas Instruments. Tête en 2 couches, les autres en 4 |  |
| T2 ★ | Largeur de cuivre pour le courant | 3 A par mm au plus, sauf 4,4 A par mm sur 1 mm entre Q1 et Q2, sous 8 A. Vias : 1,7 A au plus | Corrigé, acceptable sur une longueur aussi courte |  |
| T3 ★ | Refroidissement des transistors de puissance | AON6407 : 55 °C/W au plus sur 6,5 cm² de cuivre de 70 µm. Notre cuivre sera plus petit et plus fin, d’où les 100 °C/W supposés | **À vérifier en priorité avec P1. 9 vias de 0,25 mm sous chaque transistor, entre les fenêtres de pâte à braser** |  |
| T4 ★ | Courant par contact de prise | PH : 2 A par contact avec du fil AWG 24, trois contacts vers le Pi. ZH des roues : prise imposée par le moteur | À confirmer pour ZH |  |
| T5 ★ | Contacts de puissance et de masse entre les deux moitiés de carte | 2 pour le module 5 V, 1 pour la batterie vers la charge, 2 pour la charge, 8 pour la masse, 1 pour le 5 V | Conforme sur le papier, 1,3 A par contact au plus |  |

## Avis final

- [ ] Batterie et charge acceptées
- [ ] Carte de puissance acceptée
- [ ] Fabrication possible, remarques traitées
- [ ] Présence prévue au premier branchement de la batterie et à la première charge

Nom, date et remarques :

## Documents à joindre

- Schémas PDF et fichiers KiCad des cartes corrigées
- [Validation des cartes](board-validation.fr.md) : défauts trouvés, contrôles et hypothèses
- [Plan de tests](board-tests.fr.md) : 87 essais
- Notices du pack de batterie et du chargeur retenus

## Repères utilisés

IPC-2221 pour le cuivre, IPC-A-610 classe 2 pour les soudures, EN IEC 62368-1 pour la sécurité, IEC 62133-2 pour les cellules. Leurs textes payants n’ont pas été consultés. Il s’agit de repères pour un projet personnel, pas d’une certification.

## Sources

- Charge : [notice BQ25798](https://www.ti.com/lit/ds/symlink/bq25798.pdf), [températures de charge, Texas Instruments](https://ti.com/lit/pdf/slyt365)
- Fusible utilisé à 75 % : [guide Littelfuse](https://info.littelfuse.com/hubfs/Fuseology%20Design%20Guide.pdf)
- Démarrage progressif et blocage du retour : [note TI SLVA716](https://ti.com/lit/slva716), [note TI SLVA670](https://ti.com/lit/slva670)
- Transistors : [AO4407A](https://www.aosmd.com/sites/default/files/res/datasheets/AO4407A.pdf), [BSS138](https://www.onsemi.com/pdf/datasheet/bss138l-d.pdf)
- [AON6407](https://aosmd.com/sites/default/files/res/datasheets/AON6407.pdf) : transistor de puissance retenu
- Protection : [SMBJ](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/Littelfuse_5F00_TVS_5F00_Diode_5F00_SMBJ_5F00_Datasheet.pdf_2D00_1108540.pdf), [fusible réarmable 1812L](https://dtsheet.com/doc/1457912/datasheet)
- Moteurs : [DDSM210](https://waveshare.com/wiki/DDSM210), [ST3215-HS](https://www.waveshare.com/wiki/ST3215-HS_Servo_Motor)
- Module 5 V : [Pololu 2851](https://www.pololu.com/product/2851)
- RP2350 : [défaut des entrées et tolérance 5 V](https://www.raspberrypi.com/news/rp2350-a4/), [entrées de mesure](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-2-pico-2-datasheet.pdf)
- Prises : [JST PH](https://www.digikey.at/de/resources/datasheets/jst/ph-series-datasheet)
- Fabrication : [règles AISLER, 4 couches](https://community.aisler.net/t/4-layer-1-6mm-enig-design-rules/3733)
