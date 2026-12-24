# Plan de tests des cartes électroniques

_Version du 23 décembre 2026_

**Une carte passe à l’étape suivante seulement si tous ses essais sont réussis.** L’ordre va du moins risqué au plus risqué : carte seule, puis alimentation limitée, moteurs, et enfin batterie. Les valeurs attendues supposent les cartes corrigées selon la [validation du 23 décembre](board-validation.fr.md).

## Règles

- Noter la valeur lue dans la colonne « Relevé », même si l’essai est réussi.
- Couper aussitôt en cas d’odeur, de fumée, de composant brûlant au toucher ou de courant qui atteint la limite réglée.
- Après une réparation, refaire tous les essais de cette carte depuis le contrôle hors tension.
- Régler la limite de courant avant de brancher. Toujours brancher et débrancher hors tension.
- Garder les enfants et les animaux hors de la pièce pendant les essais de moteurs et de batterie.

## Matériel

| Matériel | Pour quoi faire |
| --- | --- |
| Multimètre avec bip de continuité et mesure de maximum | Presque tous les essais |
| Alimentation réglable 0 à 15 V, 5 A, à courant limité | Remplacer la batterie |
| Résistances de puissance : 1 Ω 50 W, 2,7 Ω 100 W, 4,7 Ω 50 W, sur métal | Charges et essai des fusibles |
| Résistances 1 kΩ | Vider les sorties coupées pour bien lire 0 V |
| Thermomètre infrarouge ou sonde | Échauffements |
| Loupe | Soudures |
| Oscilloscope d’entrée de gamme, facultatif | Pics au démarrage |
| Extincteur ou seau de sable, surface qui ne brûle pas | Batterie et charge |

Les résistances de puissance deviennent brûlantes : 30 secondes au plus par essai de fusible.

## A. Avant la commande

Je fais A1 à A4 sur les fichiers corrigés. A5 à A7 demandent une personne.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| A1 | Contrôle automatique des quatre schémas | 0 écart |  |
| A2 | Contrôle du tracé avec les règles AISLER, 4 couches au plus | 0 défaut d’isolement, de perçage ou de liaison |  |
| A3 | Courant dans le cuivre de puissance, et simulations de démarrage et de roues poussées | Pic sous 10 A, moins de 12,6 V sur les servos |  |
| A4 | Fichiers de fabrication relus : contours, perçages, couches, sens des composants | Identiques à la carte dessinée |  |
| A5 | Impression papier à l’échelle 1, vrais modules et prises posés dessus | Toutes les broches tombent en face |  |
| A6 | Aperçu du fabricant : broche 1, sens des diodes et des condensateurs | Conforme aux images des cartes |  |
| A7 | Relecture batterie, charge et puissance par une personne qualifiée | Accord écrit, remarques traitées |  |

## B. À la réception, hors tension

À faire sur chaque carte, sans rien brancher.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| B1 | Loupe : soudures (repère IPC-A-610, classe 2), ponts, composants de travers | Aucun défaut |  |
| B2 | Sens des diodes, transistors, condensateurs polarisés et modules | Conforme au schéma |  |
| B3 | Résistance entre masse et chaque alimentation : 5 V, 3,3 V, batterie, V\_SW, V\_MOT, V\_RM | Pas de bip ; plus de 100 Ω une fois la valeur stable |  |
| B4 | Résistance entre alimentations voisines : batterie et 5 V, 5 V et 3,3 V, V\_MOT et V\_RM | Pas de bip |  |
| B5 | Continuité des 36 broches entre les deux moitiés de la carte maison, et avec leurs voisines | Bip sur la bonne broche, aucun entre voisines, sauf même réseau |  |
| B6 | Chaque câble, broche par broche, avec une traction légère sur chaque fil | 1 sur 1, 2 sur 2, etc. ; aucun fil ne sort |  |
| B7 | Chaque prise présentée à l’envers et sur les prises voisines | N’entre pas, ou porte une étiquette |  |

## C. Réglette du Pi

C1 à C4 se font sans le Pi. L’alimentation se branche sur la prise vers la carte maison : broches 8, 9 et 10 au plus, broches 5, 6 et 7 à la masse.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| C1 | 5,0 V, limite 0,1 A, rien d’autre branché | Moins de 5 mA |  |
| C2 | Tension sur les broches 2 et 4 du Pi, la prise de la tête, l’ampli et le ventilateur | 4,9 à 5,0 V partout |  |
| C3 | Tension sur les broches de signal du Pi : 8, 10, 7, 29, 12, 35, 40, 37 | Moins de 0,1 V, jamais 5 V |  |
| C4 | 1 Ω sur la sortie tête, limite 5 A, 30 s au plus | Le fusible coupe, puis se réarme après refroidissement |  |
| C5 | Pi monté, limite 3 A, sans tête ni ampli | Le Pi démarre, au moins 4,8 V sur ses broches |  |
| C6 | Ventilateur, dès la mise sous tension, avant tout programme | Il tourne, avec au moins 4,5 V à ses bornes |  |
| C7 | Vitesse du ventilateur commandée à 0, 50 et 100 % | Arrêt, moyenne, pleine vitesse |  |
| C8 | Ampli : son grave, aigu, puis voix à volume normal | Son propre, le Pi ne redémarre pas |  |

## D. Carte de tête

D1 à D3 se font avec l’alimentation seule. Les autres utilisent la réglette et le Pi.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| D1 | 5,0 V, limite 0,5 A, sans écrans ni oreilles | Moins de 0,2 A |  |
| D2 | Tension 3,3 V aux prises des écrans | 3,2 à 3,4 V |  |
| D3 | USB du XIAO sur un ordinateur, alimentation débranchée | Moins de 0,5 V sur la ligne 5 V de la carte |  |
| D4 | Un écran, puis les deux : rouge, vert, bleu, image différente à gauche et à droite | Bonnes couleurs, côtés non inversés |  |
| D5 | Luminosité à 0, 50 et 100 % | Trois niveaux nets |  |
| D6 | Une oreille, puis les deux, course complète pendant une minute | Mouvement régulier, 5 V au-dessus de 4,7 V, pas de redémarrage |  |
| D7 | 50 caresses de la tête, puis 5 minutes sans toucher | Au moins 48 détectées, aucune fausse détection |  |
| D8 | Liaison avec le Pi : 10 000 messages dans chaque sens, oreilles en mouvement | Aucun message perdu ni faux |  |
| D9 | Câble du cou plié sur toute sa course, 100 fois, pendant D8 | Aucune coupure |  |

## E. Carte maison, alimentation

Les deux moitiés sont assemblées, sans Pi, moteurs, servos ni batterie. L’alimentation, réglée sur 12,0 V, remplace la batterie sur la prise XT30. Placer une résistance de 1 kΩ entre masse et V\_MOT, et une autre entre masse et le plus d’une prise de roue.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| E1 | Polarité vérifiée, limite 0,1 A, interrupteur ouvert | Moins de 0,1 mA ; V\_SW proche de 0 V |  |
| E2 | Interrupteur fermé, sans toucher au bouton | V\_SW à 12 V, 5 V à 0 V, moins de 2 mA |  |
| E3 | Limite 0,5 A, bouton maintenu | 4,8 à 5,2 V sur le 5 V, 3,2 à 3,4 V sur le 3,3 V |  |
| E4 | Bouton relâché, RP2350 sans programme (démarré avec BOOT appuyé) | Le 5 V retombe |  |
| E5 | Même état que E4, bouton maintenu : V\_MOT et prises de roues | 0 V |  |
| E6 | Programme d’essai chargé, bouton appuyé puis relâché | Le 5 V reste présent |  |
| E7 | Charge du 5 V : 2,7 Ω et 4,7 Ω en parallèle (3 A), limite 2 A, 10 minutes | Au moins 4,9 V, module 5 V sous 85 °C |  |
| E8 | E7 répété à 9,0 V, limite 2,5 A | Au moins 4,9 V, pas de coupure |  |
| E9 | Tensions lues par le RP2350 à 9,0, 11,0 et 12,6 V | Écart de 0,2 V au plus avec le multimètre |  |

## F. Carte maison, fonctions

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| F1 | MOVE activé puis coupé | V\_MOT à 12 V, puis 0 V |  |
| F2 | ROUES activé avec MOVE, puis coupé | Prises des roues à 12 V, puis 0 V |  |
| F3 | ROUES coupé, MOVE activé | 12 V aux servos, 0 V aux roues |  |
| F4 | Accéléromètre, carte posée sur ses six faces | 1 g sur le bon axe, à 0,1 g près |  |
| F5 | Capteur de distance devant un mur à 20, 50 et 100 cm | Écart de 5 cm au plus |  |
| F6 | Caresse du dos, 50 fois, puis 5 minutes sans toucher | Au moins 48 détectées, aucune fausse détection |  |
| F7 | Collier : rouge, vert, bleu, blanc faible | Bonnes couleurs, pas de clignotement |  |
| F8 | Un servo à la fois, branché sur chaque prise | Il répond et bouge sans à-coup |  |
| F9 | Liaison avec le Pi : 10 000 messages dans chaque sens | Aucun message perdu ni faux |  |
| F10 | Arrêt demandé par le bouton, avec le Pi | Le Pi s’éteint proprement, puis le 5 V se coupe |  |

## G. Carte maison, défauts provoqués

Ces essais vérifient que la carte se met en sécurité toute seule. Roues et servos débranchés.

| N° | Défaut provoqué | Attendu | Relevé |
| --- | --- | --- | --- |
| G1 | RP2350 redémarré dix fois avec MOVE et ROUES actifs | V\_MOT et roues à 0 V jusqu’à l’ordre du programme |  |
| G2 | Programme bloqué volontairement, moteurs actifs | Moteurs coupés en moins d’une seconde |  |
| G3 | Câble du Pi débranché, moteurs actifs | Moteurs coupés en moins d’une seconde |  |
| G4 | 5 V sur la prise de charge, ROUES toujours activé | Roues à 0 V, sans action du programme |  |
| G5 | 2,7 Ω sur chaque départ de servo et de roue, limite 5 A, 30 s au plus. Pour les roues, se brancher sur la sortie du fusible : la petite prise ne supporte pas ce courant | Le fusible coupe, les autres départs sont alimentés après la coupure, puis réarmement |  |
| G6 | 2,7 Ω sur le départ du collier, puis 4,7 Ω sur celui du module de charge, 30 s au plus | Le fusible coupe, puis réarmement |  |
| G7 | Alimentation déplacée sur une prise de roue : 15 V, limite 50 mA, interrupteur ouvert | V\_MOT sous 1 V : rien ne remonte vers les servos |  |
| G8 | USB du RP2350 sur un ordinateur, alimentation débranchée | Moins de 0,5 V sur la ligne 5 V |  |
| G9 | Tension baissée lentement de 12,6 à 9,0 V | Alerte, puis arrêt propre au seuil choisi |  |
| G10 | Interrupteur ouvert, moteurs actifs | V\_MOT à 0 V en moins de 0,1 s |  |
| G11 | Un servo débranché en plein mouvement, puis rebranché hors tension | Erreur signalée, les autres servos répondent |  |
| G12 | 5,0 V, limite 0,1 A, sur les broches 8 à 10 de la prise du Pi, alimentation principale débranchée | Moins de 0,5 V au point de mesure 5V : rien ne remonte vers le module |  |
| G13 | ROUES coupé, moteurs branchés, robot sur cales : tension au point de mesure V\_RM | Moins de 0,5 V : la liaison série n’alimente pas les moteurs |  |

## H. Avec les moteurs, sur alimentation

Robot sur cales, roues en l’air, sauf H5 à H7. L’alimentation est limitée à 5 A.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| H1 | Prise de chaque roue, avant branchement | Plus sur le fil rouge, masse sur le noir |  |
| H2 | Une roue, puis les deux, vitesse lente | Bon côté, bon sens, réponse à chaque ordre |  |
| H3 | Pic au démarrage de MOVE puis de ROUES, à l’oscilloscope | Moins de 10 A ; sans oscilloscope, l’alimentation ne décroche pas |  |
| H4 | Une roue bloquée à la main avec un gant | Arrêt par le programme, sans composant brûlant |  |
| H5 | Robot poussé à la main, d’abord lentement puis vite, éteint puis allumé | Maximum de V\_MOT sous 12,6 V |  |
| H6 | Robot soulevé, roues en marche | Roues coupées |  |
| H7 | Dix relevages de suite | Aucun fusible ne coupe, noter le courant maximal |  |
| H8 | 9,0 puis 11,0 V, roues et servos en marche | Tout répond, noter la tension où les roues s’arrêtent |  |

## I. Endurance, coque fermée

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| I1 | Deux heures d’usage normal, pièce à 25 °C | Composants à 85 °C au plus, coque à 45 °C au plus |  |
| I2 | Dix minutes d’usage intense, juste après I1 | Mêmes limites, aucun redémarrage |  |
| I3 | Ventilateur débranché, Pi chargé | Alerte ou ralentissement, coque à 45 °C au plus |  |
| I4 | Cent démarrages et arrêts | Aucun échec |  |

## J. Batterie et charge

**À faire avec la personne qualifiée, une fois la batterie choisie et la carte de charge reçue.** Le robot reste sous surveillance, sur une surface qui ne brûle pas.

| N° | Essai | Attendu | Relevé |
| --- | --- | --- | --- |
| J1 | Batterie seule : tension, polarité, état du boîtier et des fils | 9 à 12,6 V, plus sur la bonne broche |  |
| J2 | Fusible de 7,5 A à 50 mm au plus du plus de la batterie | Présent et du bon calibre |  |
| J3 | Premier démarrage sur batterie, puis H2 et H7 | Mêmes résultats que sur alimentation |  |
| J4 | Charge complète, robot éteint, température relevée toutes les 15 minutes | Coque et batterie à 45 °C au plus, arrêt à 12,6 V au plus |  |
| J5 | Charge, robot allumé | Roues coupées, charge qui se termine |  |
| J6 | Sonde de batterie débranchée pendant la charge | La charge s’arrête |  |
| J7 | USB-C branché : tension sur les contacts du dock | 0 V |  |
| J8 | Usage jusqu’à l’arrêt automatique | Arrêt propre avant la coupure de la batterie, noter l’autonomie |  |
| J9 | Robot rangé interrupteur ouvert, une semaine | Moins de 0,1 V de baisse |  |
| J10 | Sonde remplacée par une résistance pendant la charge : 33 kΩ (froid), puis 3,9 kΩ (chaud) | La charge s’arrête dans les deux cas, et reprend avec 10 kΩ |  |
| J11 | Courant pris sur le chargeur 5 V, batterie peu chargée | Entre 0,8 et 1,0 A |  |
| J12 | 5 V sur l’entrée du dock seule : tension sur l’entrée USB-C | Moins de 0,5 V |  |

## Décision finale

Le robot peut servir en famille quand tous les essais de B à J sont réussis et que la personne qualifiée a donné son accord. Un seul échec dans les parties G, H, I ou J suffit à le garder hors d’usage.

Refaire les parties concernées après tout changement de carte, de batterie, de chargeur ou de programme des moteurs.

## À compléter

- Programmes d’essai du RP2350, de la carte de tête et du Pi : pas encore écrits. Les parties C à J en ont besoin.
- Seuil d’alerte et d’arrêt de la batterie : à fixer avec le modèle choisi.
- Essais du dock, dont l’eau renversée : à ajouter quand son circuit sera dessiné.
- Seuils de messages, de caresses et de délais : ce sont mes propositions, à ajuster après les premiers essais.
