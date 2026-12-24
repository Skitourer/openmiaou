# Validation des cartes électroniques

_Version du 23 décembre 2026_

**Les cartes ne sont pas prêtes à être fabriquées.** Les brochages et les liaisons entre cartes sont cohérents. Les douze points trouvés sont traités dans les fichiers du 23 décembre, carte de charge comprise. Il reste la relecture par une personne qualifiée. Tout vient de calculs et de notices : aucune carte réelle n’a été essayée.

## Défauts trouvés et corrections

| N° | Défaut trouvé | Conséquence | Correction proposée |
| --- | --- | --- | --- |
| 1 | La coupure des roues ne bloque le courant que dans un sens | Robot poussé à plus de 4 km/h environ : les roues font générateur et dépassent les 12,6 V admis par les servos (jusqu’à 18 V simulés) | Deux transistors dos à dos sur les roues, une protection contre les surtensions côté roues, et SMBJ13A au lieu de SMBJ15A côté servos |
| 2 | Démarrage trop brutal des moteurs et servos | Pic simulé de 35 A, avec 500 µF supposés : la protection de la batterie peut couper | Sur Q3 et Q7 : grille à 47 kΩ, 220 nF grille-source, 22 nF grille-drain. Pic simulé : 4 A |
| 3 | Fusible de batterie de 10 A trop fort pour les transistors | À 10 A continus, environ 180 °C calculés pour une limite de 150 °C | Fusible de 7,5 A et transistors AON6407 : 82 °C environ à 7,5 A, avec un refroidissement prudent. L’AO4407A resterait trop près de sa limite |
| 4 | Le 5 V du RP2350-Zero est relié directement à sa prise USB | Brancher un ordinateur alimenterait tout le robot par son port USB | Une diode Schottky, comme sur la carte de tête |
| 5 | Quatre départs sans protection propre : tête, collier, ventilateur, module de charge | Un fil pincé peut chauffer sans que rien ne coupe | Un fusible réarmable par départ : environ 2 A pour la tête, 0,5 A pour le collier et le ventilateur, 1 A pour le module |
| 6 | Fusible réarmable 1812L200/16 suspendu chez Littelfuse, limité à 16 V, et ramené à environ 1,5 A à 45 °C | Approvisionnement incertain, coupure possible des pattes pendant le relevage | Choisir un modèle suivi, puis mesurer le courant réel des pattes |
| 7 | Transistor du ventilateur (BSS138) commandé trop bas | Jusqu’à 10 Ω à 2,75 V : ventilateur ralenti | Transistor prévu pour 2,5 V, type AO3400A, même boîtier |
| 8 | Cuivre étroit vers le fusible de la queue, et entre Q1 et Q2 | Échauffement local | Élargir ces deux passages dans la version à 4 couches |
| 9 | Aucun blocage entre notre 5 V et le Raspberry Pi | Un chargeur branché par erreur sur le Pi alimenterait notre module 5 V à l’envers | Une diode idéale à faible chute, comme sur les cartes Waveshare comparées |
| 10 | Liaison des roues en 3,3 V | Le pilote officiel travaille en 5 V : les ordres pourraient être mal lus | Un 74AHCT1G125 par roue à l’aller, 1 kΩ en série au retour |
| 11 | Module de charge non choisi | Température, durée et isolement USB-C et socle non garantis | Reprendre le bloc BQ25798 de la conception TIDA-050047, limité à 1 A par résistance |
| 12 | Liste des composants incomplète | Un monteur pourrait poser des condensateurs inadaptés | Ajouter référence fabricant, tension et type : X7R, 50 V côté batterie |

Retouches faites après le contrôle des cartes corrigées, puis revérifiées :

- **Température de charge :** la charge s’arrête à 45 °C, et non plus à 60 °C, par calcul.
- **Fusible F6 :** décalé, ses pastilles ne passent plus sous les prises voisines.
- **Chargeur BQ25798 :** deux condensateurs rapprochés. Son empreinte vient de la bibliothèque KiCad : le relecteur doit encore la comparer au dessin coté de Texas Instruments.

Deux points restent à trancher avec le choix des pièces :

- **Roues et batterie.** Waveshare annonce 9 à 28 V sur une page et 11 à 22 V sur une autre. Une batterie 3S descend vers 9 V : le comportement sous 11 V est à essayer.
- **USB-C et dock.** Les deux arrivées de 5 V doivent être isolées l’une de l’autre. Sinon, les contacts du dock seraient sous tension dès que l’USB-C est branché.

## Contrôles faits par calcul

Les normes servent de repères, sans certification. Leurs textes payants n’ont pas été consultés.

| Contrôle | Repère | Résultat |
| --- | --- | --- |
| Schémas : liaisons, brochages, câbles entre cartes, états au repos | Notices des fabricants | Cinq cartes : 357 vérifications réussies, aucun écart. Schéma et carte identiques broche par broche |
| Tracé : isolement, perçages, bords | [Règles AISLER, 4 couches](https://community.aisler.net/t/4-layer-1-6mm-enig-design-rules/3733) | Aucun défaut d’isolement, de perçage ni de liaison. Restent des remarques sur les textes imprimés et 8 liaisons de masse à un seul bras |
| Cuivre de puissance | IPC-2221 | Chutes de 78 mV au plus. Au plus 3 A par mm, sauf 4,4 A par mm sur 1 mm entre Q1 et Q2 |
| Démarrage, coupure, charge | Simulation ngspice | Avec les valeurs corrigées : pic de 4 à 5 A, roues coupées en 45 ms environ quand le chargeur arrive, 0 V sur les servos quand on pousse les roues |
| Moteurs coupés quand le programme ne tourne pas | Sûreté par défaut | Conforme sur le schéma : MOVE, HOLD et ROUES ramenés à zéro |
| Inversion de la batterie | Sûreté par défaut | Bloquée par Q1 sur le schéma, mais pas pour le module de charge |
| Choc électrique | EN IEC 62368-1 | 12,6 V, très en dessous de 60 V continus. Le vrai risque est l’échauffement et le feu |

Ces résultats portent sur les cartes corrigées : tête en 2 couches, les quatre autres en 4 couches.

## Essais à la réception

Les essais détaillés, avec les valeurs attendues et une colonne à remplir, sont dans le [plan de tests des cartes électroniques](board-tests.fr.md).

## Ce que cela ne prouve pas

Une personne qualifiée doit encore relire la batterie, la charge et la carte de puissance. Le circuit du dock et la prise USB-C ne sont pas choisis, donc pas vérifiés. Pour la batterie, demander un pack avec protection intégrée et des cellules conformes à IEC 62133-2.

Les simulations supposent la capacité des moteurs, la résistance de la batterie et des modèles simplifiés de transistors. Les empreintes des modules sont à comparer aux vraies pièces, avec une impression à l’échelle 1.

## Sources

- Roues DDSM210 : [caractéristiques et tension de 9 à 28 V](https://waveshare.com/wiki/DDSM210), [constantes du moteur](https://www.waveshare.com/ddsm210.htm), [tension de 11 à 22 V](<https://www.waveshare.com/wiki/DDSM_Driver_HAT_(A)>)
- [Servos ST3215-HS](https://www.waveshare.com/wiki/ST3215-HS_Servo_Motor)
- [Transistor AO4407A](https://www.aosmd.com/sites/default/files/res/datasheets/AO4407A.pdf) et [BSS138](https://www.onsemi.com/pdf/datasheet/bss138l-d.pdf)
- Fusible 1812L200/16 : [valeurs](https://dtsheet.com/doc/1457912/datasheet), [statut chez Littelfuse](https://littelfuse.com/products/polyswitch-resettable-pptcs/surface-mount/1812l/1812l200_16.aspx)
- [Schéma du RP2350-Zero](https://files.waveshare.com/wiki/RP2350-Zero/RP2350_Zero.pdf)
- [Module 5 V Pololu](https://www.pololu.com/product/2851) et [module LSM6DSO](https://www.pololu.com/product/2798)
