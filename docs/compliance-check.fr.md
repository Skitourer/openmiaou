# Robot chat : contrôle de conformité

_Version du 23 décembre 2026_

Le robot n’est pas encore conforme : 1 exigence demande une correction (chaleur), 1 a une solution dessinée puis mise de côté, à essayer plus tard avec de l’eau (gamelle), et 9 demandent un choix ou un réglage à préciser. La coupure séparée des roues est maintenant dans les plans des cartes. La carte de charge est dessinée ; elle et la carte maison ne sont pas à commander avant relecture par une personne qualifiée.

Ce contrôle porte sur les plans : modèle 3D, schémas des cartes, plan de câblage et guide de montage. Rien n’a été mesuré sur un vrai robot. Il suit la [liste des 35 exigences validées](safety-requirements.fr.md).

| Verdict | Nombre | Exigences |
| --- | --- | --- |
| À corriger | 1 | F1 |
| À compléter | 9 | M4, M6, E3, E4, E5, E8, E9, F2, C3 |
| À mesurer ou à essayer | 7 | M1, M2, M3, M5, E7, E10, S1 |
| À écrire (logiciel, notice) | 9 | S2, D2 à D8, N1 |
| Conforme sur les plans | 9 | M7, E1, E2, E6, E11, F3, F4, S3, D1 |

## À corriger

| N° | Constat | Correction proposée |
| --- | --- | --- |
| F1 | Simulation du robot de 35 cm, pièce à 25 °C : 38 °C sur la coque en usage normal ventilé, 39 °C en charge. En usage intense continu (17,5 W), un point atteint 46 °C. La limite est de 45 °C | Limiter dans le logiciel la durée des efforts intenses, puis mesurer. La charge est limitée à environ 1 A par la carte elle-même : avec 1,5 W de pertes au lieu de 0,6 W, un point atteindrait 55 °C |

## À compléter

| N° | Constat | À faire |
| --- | --- | --- |
| M4 | Les servos se protègent en surcharge, mais [leur couple maximal est réglé à 100 % d’origine](https://docs.waveshare.com/Memory_Map_Explanation/ST_Servo_Memory_Map_Explanation). Les moteurs-roues ne se coupent qu’[après 5 s de blocage](https://waveshare.com/wiki/DDSM210) | Régler le couple au niveau simulé (0,8 N·m aux pattes, 1,5 N·m à la queue), puis mesurer la force sur un doigt factice |
| M6 | Les roues ont maintenant leur propre transistor, coupé par défaut. Elles peuvent tourner quelques secondes pour relever le robot, quelle que soit sa position. En simulation à 35 cm : 5 s au maximum par essai, 0,25 N·m au maximum, arrêt en 0,15 s si une roue bloque. Le moteur n’a pas de commande de couple | Écrire dans le logiciel la limite de 4 km/h, la coupure si le robot est soulevé, la durée du relevé et l’arrêt sur roue bloquée. Mesurer la force sur le vrai moteur |
| E3 | Batterie 3S prévue, mais aucun modèle choisi | Choisir un modèle avec preuve EN 62133-2 |
| E4 | Circuit de protection prévu dans la batterie. La sonde arrête la charge sous 0 °C et au-dessus de 45 °C (par calcul), mais ne surveille pas la décharge | Vérifier que la protection couvre aussi la surchauffe en décharge |
| E5 | Proposition : fusible à lame mini de 7,5 A, à 50 mm au plus du + de la batterie | Faire valider le calibre par une personne qualifiée et l’ajouter à la liste d’achat |
| E8 | Moteurs coupés par défaut, résistances R5 et R8 passées à 4,7 kΩ. Le chien de garde est écrit pour la [carte de tête](head-board.fr.md), jamais essayé dessus, et manque pour le corps | L’essayer sur la tête, l’écrire pour le corps |
| E9 | Prises impossibles à brancher à l’envers, mais les deux prises de moteur sont identiques, comme les trois prises de servos | Repérer les câbles par couleur et vérifier au démarrage que chaque roue est du bon côté |
| F2 | Cadre et trappe de batterie prévus en filament ignifugé V-0 | Choisir le filament, par exemple [Prusament PETG V0](https://help.prusa3d.com/article/petg-v0_1050343). La page consultée ne cite pas la MK3S : à vérifier avant l’achat |
| C3 | Cartes prévues sans plomb | Le préciser à la commande, finition comprise |

## À mesurer ou à essayer

| N° | Ce qu’on sait | Essai |
| --- | --- | --- |
| M1 | Oreilles souples et formes arrondies | Contrôle au toucher des pièces imprimées, puis après une chute |
| M2 | Dans le modèle à 35 cm : 4,3 mm entre patte et roue, sous la limite de 5 mm, et 16,5 mm entre tête et collier. Des entrées en biseau de 5 à 12 mm restent près des roues | Cou, queue, hanche et pattes à essayer en mouvement avec des tiges de 5 et 12 mm, moteurs à force réduite |
| M3 | Roue pleine, environ 3 mm entre la roue et le flanc | Essai avec une mèche de cheveux factice |
| M5 | Batterie enfermée dans un cadre vissé | Chutes et chocs, d’abord avec une batterie factice |
| E7 | Une protection réarmable de 2 A par branche de moteurs | Moteur bloqué, avec mesure de température |
| E10 | Gamelle dessinée, mise de côté et à reprendre plus tard : un aimant du robot doit fermer des contacts étanches. Par calcul, 0 V sans robot, même mouillée et même avec une panne simple. Avec un aimant tout près et beaucoup d’eau, 5 V restent possibles, limités à environ 1,3 A | Relecture de la carte, puis mesure de la tension avec de l’eau, robot absent puis posé |
| S1 | Aucun niveau sonore connu | Mesure au sonomètre à 50 cm, puis limite dans le logiciel |

## À écrire

S2 et D2 à D8 forment le cahier des charges du logiciel. Le [logiciel de la tête](head-software.fr.md) et le [programme de la carte de tête](head-board.fr.md) en couvrent une partie, en simulation seulement. Pour D4, le logiciel devra bloquer tout envoi d’images ou de sons hors de la maison, sauf dans un mode alarme activé volontairement. Le collier lumineux peut servir de voyant pour D5. La notice N1, avec sa version pour les enfants, s’écrira quand la batterie et le dock seront fixés.

## Conforme sur les plans

| N° | Pourquoi |
| --- | --- |
| M7 | Deux aimants, tous deux enfermés : celui du haut-parleur derrière la grille, et celui de la gamelle (6 x 12 mm), collé dans le porte-prises derrière le poitrail vissé |
| E1 | Batterie 3S : environ 12,6 V au maximum |
| E2 | Chargeur USB-C du commerce, aucun 230 V dans le robot ni dans le dock |
| E6 | Trappe fermée par 2 vis, batterie sur connecteur |
| E11 | Un transistor coupe les roues dès que le chargeur est branché, sans passer par le logiciel. Vérifié dans les fichiers de la carte avant ; à essayer sur la vraie carte |
| F3 | Aucun textile ni fourrure ; la mousse de 0,5 mm sous la batterie reste à choisir difficilement inflammable |
| F4 | Pièces de structure consultées en PETG ; à confirmer avec la simulation thermique |
| S3 | [Capteur de classe 1](https://cdn.sparkfun.com/assets/6/e/3/0/6/vl53l5cx-datasheet.pdf) derrière une simple ouverture, sans lentille |
| D1 | Radio du Pi 5 et de la carte de tête, sans amplificateur ; certificats à joindre |

## Vitesse de 4 km/h

Avec des roues de 140 mm, 4 km/h correspond à 152 tours par minute. [Le moteur plafonne à 210 à vide et sa vitesse nominale est de 98](https://waveshare.com/wiki/DDSM210), soit environ 2,6 km/h. Près de 4 km/h, il lui restera peu de force pour garder l’équilibre. La vitesse réelle utilisable sera donc à trouver sur la base roulante, avec 4 km/h comme plafond.
