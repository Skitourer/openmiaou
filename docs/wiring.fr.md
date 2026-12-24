# Plan de câblage du robot chat

_Version du 22 décembre 2026_

Une petite carte dans la tête pilote les yeux, les oreilles et le toucher. Seuls la nappe de la caméra et 7 fils traversent alors le cou.

## Vue d’ensemble

```mermaid
flowchart TB
  subgraph head[Tête]
    CAM[Caméra<br/>Camera Module 3]
    HB[Carte de tête, ESP32-S3<br/>yeux, oreilles, toucher]
    EYES[2 yeux, 2 oreilles]
    TOUCH[Toucher, micros]
    HS[Servo de tête]
  end
  subgraph body[Corps]
    PI[Raspberry Pi 5<br/>vision, voix, décisions]
    MB[Carte maison<br/>charge, 5 V, équilibre, bus des servos]
    BAT[Batterie 3S<br/>fusible, protection]
    ACT[2 roues, 5 servos<br/>cou, pattes, queue]
    CHG[USB-C et gamelle]
    DIST[Capteur de distance]
  end
  CAM -- nappe caméra --> PI
  HB -- 5 V et série, 4 fils --> PI
  HS -- bus, 3 fils --> MB
  HB --- EYES
  TOUCH --- HB
  PI --- MB
  BAT --- MB
  MB --- ACT
  CHG --- MB
  DIST --- MB
```

Les écrans des yeux ont besoin de fils courts. Les piloter depuis le corps ferait passer au moins 13 fils de plus dans le cou.

## Liste des câbles

Les sections sont mes choix de départ, à confirmer sur les fiches des composants.

| Câble | De | Vers | Conducteurs | Section | Connecteur | Longueur à prévoir |
| --- | --- | --- | --- | --- | --- | --- |
| Nappe caméra | Caméra | Pi 5 | Une seule pièce, 15 broches (16 mm) vers 22 broches (11,5 mm) | Nappe plate | Clipsée des deux côtés par un loquet, sans soudure | 300 mm |
| Liaison de tête | Carte de tête | Réglette du Pi | 4 : 5 V, masse, émission, réception (série) | AWG 24 et 28 | JST-PH 4 broches des deux côtés | 300 mm |
| Bus, branche cou | Carte maison | Servo de cou, puis servo de tête | 3 : alimentation, masse, données | AWG 22 | 5264 3 broches | 300 mm |
| Bus, branche pattes | Carte maison | 2 servos de pattes | 3 | AWG 22 | 5264 3 broches | 100 mm chacun |
| Bus, branche queue | Carte maison | 2 servos de queue | 3 | AWG 22 | 5264 3 broches | 300 mm |
| Roues | Carte maison | 2 moteurs-roues | 4 par roue | Câble du moteur | ZH 1,5 mm 4 broches aux deux bouts, prise sur le côté du moteur | 80 mm |
| Batterie | Batterie | Carte maison | 2 pour la puissance, 2 pour la sonde de température | AWG 16 pour la puissance | XT30 et JST-ZH 2 broches (sonde) | 80 mm |
| Alimentation du Pi | Carte maison | Réglette du Pi | 3 paires 5 V et masse | AWG 24, 3 fils par pôle | JST-PH 10 broches des deux côtés | 150 mm |
| Données du corps | Carte maison | Réglette du Pi | 4 : masse, arrêt, émission, réception, dans le même câble que l’alimentation | AWG 28 | Même prise JST-PH 10 broches | 150 mm |
| Haut-parleur | Ampli, sous la réglette du Pi | Haut-parleur | 2 torsadés | AWG 24 | Petite prise en ligne, accessible poitrail ouvert | 100 mm |
| Yeux | Carte de tête | 2 écrans | 8 par écran | Câble fourni | PH 2,0 mm côté écran, soudé côté carte | 100 mm |
| Oreilles | Carte de tête | 2 micro-servos | 3 par servo | Câble fourni | Barrette 2,54 mm | 80 mm |
| Toucher tête et dos | Pastilles cuivre | Carte de tête, carte maison | 2 : pastille et masse | AWG 28 | JST-PH 2 broches côté carte | 80 mm (tête), 250 mm (dos) |
| Collier lumineux | Carte maison | Collier | 3 | AWG 24 | JST-PH 3 broches côté carte | 270 mm |
| Charge : USB-C et gamelle, un seul câble | Porte-prises | Carte maison | 4 : 5 V USB, 5 V dock, masse (2). La détection reste sur le porte-prises | AWG 24, 1 fil par entrée | JST-PH 4 broches côté carte | 50 mm |
| Capteur de distance | VL53L5CX | Carte maison | 5 : alimentation, masse, I2C (2), mise en veille | AWG 28 | Soudé côté capteur, JST-PH 6 broches côté carte | 80 mm |
| Interrupteur général et bouton marche/veille | Platine du dos | Carte maison | 4 : 2 par contact | AWG 28 | Soudé côté boutons, JST-PH 5 broches côté carte, une libre | 350 mm |
| Charge de la batterie | Carte de charge | Carte maison | 6 : 5 V USB, 5 V dock, masse (2), sonde, + batterie | AWG 24 | JST-PH 6 broches des deux côtés, couché sur la carte de charge | 150 mm |

**Nappe caméra.** Prendre la version récente de la nappe officielle « Standard-Mini » de 300 mm, étroite sur presque toute sa longueur ([changement d’août 2025](https://pip-assets.raspberrypi.com/categories/1267-pcn/documents/RP-009201-PC-1-15%20to%2022%20pin%20camera%20cables%20Rev%202.pdf)). Contacts vers les prises réseau sur le Pi 5 ([Arducam](https://arducam-doc.pages.dev/Raspberry-Pi-Camera/Native-camera/Quick-Start-Guide)), vers la carte sur la caméra ([Raspberry Pi](https://www.raspberrypi.com/quickstart/raspberry-pi-camera-module-3/)). Ce sens impose un seul pli, en boucle souple, au-dessus du Pi. La nappe courte livrée avec la caméra ne suffit pas.

**Ventilateur.** Il se branche sur la réglette du Pi par 2 fils AWG 28 et une prise JST-PH 2 broches, 80 mm. Le rôle de chaque broche est dans le dossier [Cartes électroniques du robot chat](electronics.fr.md).

**Carte d’extension (V2).** Elle se branche sur la réglette du Pi par un câble tout fait à 4 fils (JST-SH, brochage Qwiic) : masse, 3,3 V, SDA, SCL. La prise reste vide en V1.

Chaque câble se branche juste après la pose de son composant. Deux exceptions : les câbles du Pi et de la carte de charge se branchent sur la carte maison avant de la poser, car leurs prises sont cachées ensuite. La carte maison est donc posée tôt, dans cet ordre : pattes, queue, carte maison, fil de batterie (bout libre isolé), bascule, moteur droit, moteur gauche, Pi, carte de charge, ventilateur, boutons, haut-parleur, capteur, cou, tête, caresse du dos, collier, prises de charge. Les prises de la carte maison sont espacées pour des doigts d’adulte, contrôlées une par une dans le modèle 3D. Le détail est dans le [guide de montage](assembly.fr.md).

## Passage des articulations

Le cou est le point difficile : il tourne de 70° de chaque côté.

- **Cou, gauche et droite.** Les fils et la nappe passent à plat devant le servo, dans une fente de 18 x 7,5 mm, la nappe devant et les fils derrière. La nappe est retenue par une fente à l’avant de l’étagère. Il lui reste au moins 18 mm de mou tête droite ; tourner de 70° en consomme environ 8 (calculé, pas essayé).
- **Tête, haut et bas.** La nappe se plie dans son sens souple, par une encoche au bord avant du cou. Son rayon calculé ne descend pas sous 9 mm, de -40° à 15°.
- **Queue, lever.** Trois fils passent près de l’axe de la hanche, avec 15 mm de mou.
- **Queue, bascule.** Aucun fil ne la traverse : le servo est dans la hanche.
- **Pattes et roues.** Aucun fil ne traverse d’articulation.

Chaque câble est attaché de part et d’autre de sa boucle, pour que la traction ne tire jamais sur un connecteur. La tête sur son socle servira à tester la nappe du cou : c’est la pièce la plus fragile. Une caméra USB à câble rond serait la solution de repli.

## Alimentation et sécurité par défaut

Le principe : tout est coupé tant qu’aucune condition matérielle n’autorise le courant. Aucun logiciel n’intervient dans cette protection.

### Dock gamelle

Mis de côté pour l’instant : les contacts restent sur le robot, le dock sera repris plus tard. Un aimant enfermé dans le robot ferme trois contacts étanches dans la gamelle. Deux d’entre eux réveillent le chargeur USB-C, qui [ne met pas de tension tant qu’il ne détecte pas d’appareil](https://www.renesas.com/en/support/engineer-school/usb-power-delivery-03). Le troisième, avec une résistance de 1 kΩ dans le robot, autorise un interrupteur électronique limité à environ 1,3 A.

| Situation | Ce qui est prévu (calculé, pas essayé) |
| --- | --- |
| Gamelle vide, sèche ou mouillée | Pas d’aimant : le chargeur n’est pas réveillé, 0 V sur les broches |
| Pièce ou trombone entre deux broches | Pas d’aimant : 0 V |
| Une seule panne (contact collé, interrupteur en court-circuit) | Toujours 0 V sans aimant |
| Aimant posé tout près et beaucoup d’eau, sans robot | 5 V possibles, courant limité à environ 1,3 A |
| Robot qui arrive | Masse et 5 V touchent d’abord, la détection en dernier |
| Robot qui part | La détection se coupe en premier, ce qui vise à éviter les étincelles |
| Court-circuit pendant la charge | L’interrupteur se coupe et le reste jusqu’au départ du robot ; un fusible réarmable double la protection |
| Contacts du robot touchés hors de la gamelle | La batterie est isolée par deux barrages en série : le circuit de charge et une diode |

Les contacts du robot sont en retrait dans trois fentes de 13 x 6,6 mm. Le 5 V et la masse sont aux deux extrémités, à 34 mm l’un de l’autre. La charge est limitée à environ 5 V et 1 A pour que la coque reste tiède, donc plutôt une nuit, robot éteint. Une charge plus rapide, jusqu’à 5 V et 3 A, demanderait d’éloigner la carte de charge de la coque.

Risques restants : de l’eau renversée pendant la charge touche des contacts sous 5 V et peut les corroder. La gamelle ne doit jamais contenir d’eau. Les broches dépassent de 6 mm de leurs nez arrondis et doivent y rentrer si on appuie. Carte de 52 x 27 mm à vernir, à faire relire par une personne qualifiée avant la première mise sous tension.

### Dans le robot

- Batterie avec circuit de protection intégré, sonde de température (10 kΩ, type 103AT) et fusible de 7,5 A au plus près du pôle positif.
- Une protection réarmable par branche : cou, pattes, queue, roue gauche, roue droite. Les roues ont en plus leur propre coupure, active dès que le chargeur est branché.
- Interrupteur général en haut du dos, en retrait de la coque. Il commande un transistor de puissance sur la carte maison, qui coupe tout ce qui vient après. Il ne porte donc pas le courant des moteurs, et quatre fils fins suffisent. Si son câble se débranche ou se coupe, le robot s’éteint.
- Bouton marche/veille à côté : un appui demande au Raspberry Pi de s’arrêter proprement, puis la carte coupe son 5 V. À utiliser avant l’interrupteur général, pour ne pas abîmer la carte mémoire.
- L’entrée de la carte maison reste reliée à la batterie même interrupteur coupé. Pour ouvrir le robot ou le ranger longtemps, débrancher aussi la batterie.
- La batterie et la charge doivent être relues par une personne qualifiée avant la première mise sous tension.

## À vérifier avant de commander

- [ ] Tension des moteurs-roues : la fiche donne 11 à 22 V, puis 9 à 28 V dans son mode d’emploi. Une batterie 3S descend sous 11 V en fin de charge.
- [ ] Équilibre avec les vrais moteurs-roues : ils n’ont pas de commande en couple, seulement vitesse, position et boucle ouverte. À tester dès l’étape de la base roulante.
- [ ] Carte de la gamelle : 0 V sans robot, à sec puis avec de l’eau, avec le chargeur choisi et dans les deux sens de la prise. Distance à laquelle l’aimant ferme les contacts, à mesurer.
- [ ] Endurance de la nappe au cou : quelques milliers d’allers-retours sur le socle.
- [ ] Courant des oreilles, alimentées par le 5 V du câble de tête.
- [ ] Schéma du transistor de l’interrupteur général, à faire relire avec la batterie : courant de pointe des moteurs, courant de fuite à l’arrêt, comportement pendant la charge.

## Sources

- [Fiche du moteur DDSM210](https://waveshare.com/wiki/DDSM210), Waveshare
- [Nappe 22 vers 15 broches, 300 mm](https://www.adafruit.com/products/5819), Adafruit
- [Détection USB-C](https://www.renesas.com/en/support/engineer-school/usb-power-delivery-03), Renesas : la sortie reste à 0 V jusqu’à la détection
- [Chargeur BQ25792](https://ti.com/document-viewer/lit/html/SLUSDG1), Texas Instruments : même famille que le BQ25798 retenu pour charger la batterie 3S depuis 5 V
- [Interrupteur R1933A](https://www.gotronic.fr/art-interrupteur-r1933a-4211.htm), GoTronic : découpe 19 x 13 mm, 0,90 €
- [Bouton-poussoir R1381B](https://www.gotronic.fr/art-bouton-poussoir-r1381b-33055.htm), GoTronic : perçage 5 mm, 1,50 €
- [Interrupteur à transistor](https://www.pololu.com/product/2815), Pololu : exemple de carte toute faite, 4,5 à 40 V, 16 A
