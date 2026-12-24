# Cartes électroniques du robot chat

_Version du 23 décembre 2026_

Le robot utilise six cartes, toutes à 4 couches au plus : deux pour la carte maison, une de charge, une dans la gamelle, une dans la tête, une sur le Raspberry Pi. Elles sont dessinées mais pas fabriquées. **La réglette et la carte de tête suffisent pour l’étape 1. La carte de charge, celle de la gamelle et les deux moitiés de la carte maison attendent une relecture par une personne qualifiée.**

## Les six cartes

| Carte | Taille | Cuivre | Rôle | Étape |
| --- | --- | --- | --- | --- |
| Réglette du Pi | en L, sur les broches du Pi | 4 couches | Relie le Pi à la tête, au corps, à l’ampli et au ventilateur | 1 |
| Carte de tête | 31,6 x 37 mm | 2 couches | Pilote les yeux, les oreilles et la caresse, avec un XIAO ESP32-S3 Plus | 1 |
| Carte maison, avant | 82 x 31 mm | 4 couches | Reçoit toutes les prises du corps, coupe la puissance (batterie, moteurs, roues) et porte les fusibles réarmables | 2 et 3 |
| Carte maison, arrière | 52,6 x 33 mm | 4 couches | Fabrique le 5 V, garde l’équilibre, avec un RP2350-Zero et un LSM6DSO (accéléromètre et gyroscope) | 2 et 3 |
| Carte de charge | 28 x 31 mm | 4 couches | Charge la batterie 3S depuis l’USB-C ou le dock, avec un BQ25798 | 3 |
| Carte de la gamelle | 52 x 27 mm | 2 couches | Ne laisse passer le 5 V que si le robot est posé : contacts étanches fermés par un aimant, interrupteur TPS2552 limité à environ 1,3 A | 3 |

Les deux moitiés de la carte maison sont soudées à angle droit par une barrette de 2 x 18 broches. L’ensemble coulisse dans les rainures du cadre, au-dessus de la batterie.

## Circulation de l’énergie

```mermaid
flowchart LR
  BAT[Batterie 3S<br/>fusible 7,5 A proposé] --> GEN[1. Général<br/>interrupteur du dos]
  GEN --> CONV[Convertisseur<br/>5 V, 5 A] --> PI[Raspberry Pi<br/>et tête, collier, air]
  GEN --> MOVE[2. Mouvement<br/>coupé par défaut] --> SERVO[Servos<br/>cou, pattes, queue]
  MOVE --> WHEELS[3. Roues<br/>coupées par défaut] --> MOT[Moteurs de roues]
  USB[Chargeur 5 V<br/>USB-C ou dock] --> CHG[Carte de charge<br/>BQ25798, à relire] --> BAT
  USB -. bloque les roues par un circuit, sans logiciel .-> WHEELS
```

Le Raspberry Pi peut rester allumé pendant que les moteurs sont coupés. Les roues ont leur propre coupure : les pattes et la queue restent utilisables pour se relever.

## Sécurités prévues

Ces protections sont dessinées, pas encore testées.

- **Moteurs coupés par défaut.** Des résistances de rappel de 4,7 kΩ maintiennent les commandes à zéro tant que le programme ne tourne pas. Cette valeur basse tient compte d’un défaut connu des entrées du RP2350 (version A2).
- **Roues coupées à part.** Le programme les coupe si le robot est soulevé. Après une chute, il peut les faire tourner quelques secondes pour se relever, quelle que soit sa position : 0,25 N·m au maximum dans la simulation, arrêt dès qu’une roue force ou bloque.
- **Roues bloquées en charge.** Dès que le chargeur est présent, un transistor coupe les roues sans passer par le programme.
- **Un fusible réarmable par départ** : queue, cou, pattes, roue gauche, roue droite, collier, tête, ventilateur, charge et prise d’extension.
- **Un fusible près de la batterie.** Proposition : 7,5 A à lame mini, à 50 mm au plus du plus de la batterie, sur du fil de section AWG 16.
- **Batterie protégée par elle-même.** Elle doit avoir son propre circuit de protection et une sonde de température.
- Charge arrêtée sous 0 °C et au-dessus de 45 °C. La sonde de la batterie, de type 10 kΩ 103AT obligatoire, commande directement le chargeur, sans passer par le programme. Dès 31 °C environ, la charge s’arrête 0,4 V plus tôt.
- **Matériaux.** Cartes sans plomb (finition ENIG). Cadre et trappe de batterie en filament ignifugé V-0.

## Prises de la carte maison

Les prises de tailles différentes servent de détrompeurs. Trois paires restent identiques et demandent une étiquette : les deux moteurs, et les trois servos entre eux.

| Prise | Type | Broche 1 vers la dernière |
| --- | --- | --- |
| Batterie | XT30 | masse, + batterie |
| Queue, cou, pattes (3 prises) | Molex 5267, 3 broches | masse, alimentation, bus de servos |
| Moteurs gauche et droit (2 prises) | JST ZH 4 | RX, TX, masse, alimentation |
| Capteur de distance | JST PH 6 | 3,3 V, masse, SDA, SCL, libre, veille |
| Interrupteur et bouton | JST PH 5 | interrupteur, masse, bouton, masse, libre |
| Arrivée de charge 5 V | JST PH 4 | 5 V USB, 5 V dock, masse, masse |
| Caresse du dos | JST PH 2 | pastille, masse |
| Collier lumineux | JST PH 3 | 5 V, signal, masse |
| Sonde de batterie | JST ZH 2 | sonde, masse |
| Raspberry Pi (dessus de la carte arrière) | JST PH 10 | masse, arrêt, TX, RX, masse x 3, 5 V x 3 |
| Carte de charge (dessus de la carte arrière) | JST PH 6 | 5 V USB, 5 V dock, masse x 2, sonde, + batterie |

## Prises de la réglette et de la carte de tête

| Carte | Prise | Type | Broche 1 vers la dernière |
| --- | --- | --- | --- |
| Réglette | Raspberry Pi | embase 2 x 20, dessous | broches du Pi |
| Réglette | Carte maison | JST PH 10 | masse, arrêt, TX, RX, masse x 3, 5 V x 3 |
| Réglette | Tête | JST PH 4 | 5 V, masse, TX, RX |
| Réglette | Ampli DFR0954 | 5 fils soudés | 5 V, masse, BCLK, LRC, DIN |
| Réglette | Ventilateur | JST PH 2 | 5 V, retour commandé |
| Réglette | Carte d’extension (V2) | JST SH 4 | masse, 3,3 V (fusible réarmable de 0,2 A), SDA, SCL |
| Tête | Écrans gauche et droit | 8 fils soudés chacun | 3,3 V, masse, MOSI, SCK, CS, DC, RST, rétroéclairage |
| Tête | Oreilles gauche et droite | barrette 3 | signal, 5 V, masse |
| Tête | Liaison vers le Pi | JST PH 4 | 5 V, masse, TX, RX |
| Tête | Caresse de la tête | JST PH 2, couchée | pastille, masse |

Le ventilateur tourne par défaut dès que le Pi est alimenté. Le Pi peut ensuite régler sa vitesse par la broche 11 (GPIO17).

## Température

Coque fermée, le Raspberry Pi chauffe trop : un ventilateur de 30 x 30 x 10 mm est donc ajouté. Valeurs calculées, pièce à 25 °C, usage normal de 10 W, ventilateur à droite :

| Élément | Coque fermée | Avec ventilateur | Limite visée |
| --- | --- | --- | --- |
| Puce du Raspberry Pi | 82 °C | 58 °C | [80 °C](https://www.raspberrypi.com/news/heating-and-cooling-raspberry-pi-5/) |
| Batterie | 42 °C | 34 °C | 45 °C en charge (exemple de cellule) |
| Plastique interne | 57 °C | 45 °C | [68 °C](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2023/10/c34f5f47-tds_prusament-petg_n_de.pdf) |
| Surface de la coque | 47 °C | 38 °C | 45 °C |

**Usage intense.** À 17,5 W en continu, ventilé, un point de la coque atteindrait 46 °C, soit 1 °C de trop. Le programme devra donc limiter la durée des efforts intenses.

**Charge lente.** L’entrée est limitée à environ 1 A sous 5 V, soit 0,6 W de pertes estimées : 38 °C au plus sur la coque robot éteint, 39 °C robot allumé et ventilé. Avec 1,5 W de pertes, un point atteindrait 55 °C. Ne remplace donc pas les résistances R2 et R3 qui fixent cette limite.

Ces chiffres sont des estimations : une partie des puissances est supposée, la tête n’est pas calculée, rien n’est mesuré.

## À faire relire avant toute commande

Une personne qualifiée en électronique de puissance et en batteries au lithium doit valider ces points. **Ne commande pas la carte maison avant.**

- [ ] Choix de la batterie 3S, de son circuit de protection et de sa sonde
- [ ] Schéma de la carte de charge BQ25798 : réglage 3S 12,6 V, entrée limitée à environ 1 A, seuils de la sonde
- [ ] Empreinte du BQ25798 (RQM0029A, bibliothèque KiCad) à comparer au dessin coté de TI
- [ ] Fusible de batterie : calibre, porte-fusible, section du fil
- [ ] Transistors de puissance AON6407 : échauffement et appel de courant au démarrage
- [ ] Comportement quand les moteurs freinent et renvoient du courant
- [ ] Schéma complet des deux moitiés de la carte maison

Carte de la gamelle, mise de côté pour l’instant et à faire relire aussi le moment venu : elle doit rester à 0 V sans robot, même mouillée. Elle est à vernir, et à essayer avec de l’eau avant tout usage.

## Fabriquer et contrôler

1. Mesurer les vrais composants : écrans, connecteurs, modules XIAO et RP2350-Zero. Leurs cotes viennent des plans des fabricants.
2. Commander d’abord la réglette et la carte de tête, avec leurs composants montés si possible. Tout tient ensuite avec quelques soudures de fils.
3. Avant de brancher le Pi, contrôler au multimètre l’absence de court-circuit entre 5 V et masse.
4. Premier essai sur une alimentation de laboratoire à courant limité, sans le Pi.
5. Pour la carte maison, attendre la relecture, puis faire le premier essai sans batterie et sans moteurs, avec cette même personne.

Les fichiers sont dans `hardware/electronics` : sources KiCad, schéma PDF, positions des composants et deux images par carte, plus `components.csv` pour l’ensemble. Les fichiers de fabrication (Gerber) ne sont pas publiés tant que la relecture n’est pas faite.

Contrôles déjà faits par logiciel : aucune liaison manquante ni défaut d’isolement, liaisons identiques entre schéma et carte, 418 vérifications électriques réussies, courants et chutes de tension calculés. Ils ne remplacent ni la relecture ni les essais.
