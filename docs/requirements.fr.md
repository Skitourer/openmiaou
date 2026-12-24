# Exigences de conception du robot chat

_Version du 23 décembre 2026_

Chaque nouvelle version du robot doit respecter ces exigences avant d’être présentée comme terminée.

## Le robot

| N° | Exigence |
| --- | --- |
| R1 | Compagnon pour la maison, pour les enfants et les adultes |
| R2 | Forme de chat, avec les proportions validées, tout agrandi à **35 cm** de haut |
| R3 | Il roule, voit avec une caméra, parle et se connecte au wifi |
| R4 | Priorités de la première version : regard, émotions, voix. Ensuite les caresses. Plus tard : caméra mobile et retour à la base |
| R5 | La tête tourne à gauche et à droite, et vers le haut pour suivre le regard d’une personne |
| R6 | Il se relève seul quand il tombe, y compris sur le flanc, à l’aide des pattes et de la queue. Il miaule s’il n’y arrive pas |
| R7 | Il apprend de son environnement, avec un entraînement sur jumeau numérique pour certaines tâches |
| R8 | Construction en trois étapes : tête seule sur un socle, base roulante, corps complet |
| R9 | Ambitieux, mais réalisable facilement à la maison : pièces imprimables sur la Prusa MK3S (250 x 210 x 210 mm), soudure simple, cartes électroniques sous-traitées si besoin |
| R10 | Rien n’est commandé ni imprimé avant la version stable |

## Mécanique et coques

| N° | Exigence |
| --- | --- |
| M1 | Un squelette interne porte tous les composants. Les pièces extérieures ne sont que des coques vissées dessus |
| M2 | Aucune pièce interne ne bouge quand le robot roule ou tombe |
| M3 | Aucun espace sans coque près des roues |
| M4 | Les pièces emboîtées entrent vraiment l’une dans l’autre, avec un jeu prévu (0,3 mm pour la queue) |
| M5 | Aucune position de repos où le robot reste bloqué : la queue sert d’appui arrière |
| M6 | Chaque composant est dessiné d’après les cotes de son fabricant. Une cote supposée est signalée comme telle |
| M7 | Le capteur de distance est intégré dès maintenant, avec sa fixation et son câble |
| M8 | De la place est réservée pour d’autres capteurs et une carte d’extension |
| M9 | Interrupteur général et bouton marche/veille dans le dos |

## Fixations, montage et entretien

| N° | Exigence |
| --- | --- |
| F1 | Chaque pièce est réellement fixée, et on voit comment. Aucune pièce ne flotte |
| F2 | Chaque vis traverse un vrai trou et prend dans un insert, un écrou ou un avant-trou, sur le plan comme dans le film. Toutes les vis, tous les inserts et les écrous sont dans le modèle 3D, avec leur vraie longueur et leur vraie tête, et ne gênent aucune pièce |
| F3 | L’outil passe : tournevis, clé et fer à souder ont un accès droit sur toute leur longueur |
| F4 | Un insert laiton entre droit, dans une face plate, à la bonne profondeur, et ne dépasse jamais vers la coque |
| F5 | Une tête de vis appuie à plat, jamais sur une surface en pente |
| F6 | Le premier montage est ergonomique, dans un ordre logique et vérifié en 3D pas à pas |
| F7 | Le démontage pour l’entretien est ergonomique : une coque ou la batterie sort sans tout défaire ni débrancher |
| F8 | Un détrompeur sur chaque pièce critique, pour qu’elle ne se monte que dans le bon sens |
| F9 | Pour chaque pièce ajoutée : prévoir tout de suite sa fixation, son câble et l’accès de l’outil |
| F10 | Une platine d’essai pour s’exercer à poser les inserts, à imprimer juste avant les pièces définitives |

## Câblage, électronique et recharge

| N° | Exigence |
| --- | --- |
| E1 | Tous les câbles sont dessinés, avec leur trajet, leur prise et leur attache, et du mou aux articulations |
| E2 | Chaque composant est branché juste après sa pose, l’un après l’autre. Le câblage est une vraie exigence de conception : le passage des câbles et leur branchement doivent être possibles avec des doigts d’adulte |
| E3 | Les connecteurs restent accessibles pour l’entretien, et la tête se débranche au cou |
| E4 | Recharge par USB-C dès la première version |
| E5 | Station de recharge fixe en forme de gamelle, contacts au poitrail, prévue dès maintenant et construite plus tard |
| E6 | Station de recharge sûre par défaut, sans dépendre du logiciel, sans court-circuit possible |
| E7 | Raspberry Pi 5 dans le robot. Un serveur domotique local ou un ordinateur peuvent aider |
| E8 | Accéléromètre et gyroscope sur la carte du corps pour l’équilibre et la détection de chute |
| E9 | Une personne qualifiée relit la batterie, la charge et la carte de puissance avant fabrication et mise sous tension |
| E10 | Cartes électroniques à 4 couches au plus, dans la mesure du possible, pour rester dans le standard et limiter le prix |
| E11 | Fonctionnement et sécurité des cartes validés selon les standards du domaine, surtout la puissance, sans alourdir un projet fait maison |

## Température et sécurité

Les 35 exigences de sécurité validées sont dans la [liste d’exigences type CE](safety-requirements.fr.md). Celles qui pèsent le plus sur le dessin :

| N° | Exigence |
| --- | --- |
| S1 | 45 °C au maximum sur toute surface que l’on peut toucher, charge comprise |
| S2 | Ventilateur gardé, module de charge sur entretoises et loin de la coque |
| S3 | Plastique, batterie et Raspberry Pi restent sous leurs limites de température |
| S4 | 4 km/h au maximum |
| S5 | Quand le robot est tombé, les roues peuvent tourner quelques secondes pour l’aider à se relever, quelle que soit sa position. Elles sont coupées s’il est soulevé ou en charge, et dès qu’une roue force ou bloque |
| S6 | Station de recharge sans danger, même avec de l’eau renversée |
| S7 | Fusible près de la batterie, protection de la batterie indépendante du logiciel |
| S8 | Pas de coincement possible pour les doigts autour des roues, des pattes, du cou et de la queue |
| S9 | Jamais d’images ni de sons envoyés sur Internet. Un mode « invités » coupe caméra et micro |

## Contrôles à refaire à chaque version

1. Collisions entre pièces, au repos et sur toute la course des articulations.
2. Montage simulé pas à pas, câbles compris, puis démontage des coques et de la batterie.
3. Chaque vis : trou, prise dans la matière, appui plat, longueur, passage de l’outil.
4. Chaque insert : face plate, profondeur suffisante, aucun dépassement.
5. Chaque câble : trajet libre, passage et branchement possibles avec des doigts d’adulte à l’étape prévue, attache, mou aux articulations.
6. Équilibre, chutes et relevage simulés.
7. Températures recalculées si la forme, la puissance ou la place d’un composant change.
8. Taille et sens d’impression sur la MK3S.
9. Documents et modèles mis à jour, versions périmées supprimées, films de moins de 8 Mo.
10. Bilan écrit : ce qui est vérifié, ce qui est supposé, ce qui reste à mesurer sur les vraies pièces.
