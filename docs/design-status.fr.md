# Bilan de la version 35 cm

_Version du 23 décembre 2026_

Sur 49 exigences, 31 sont respectées sur les plans, 9 restent à essayer sur de vraies pièces, 8 à écrire, choisir ou faire relire, et 1 n’est pas encore respectée (chaleur en effort intense).

Tout vient de calculs et de simulations : rien n’a été mesuré sur un vrai robot. Une personne qualifiée doit relire la batterie, la charge et les cartes de puissance avant fabrication et mise sous tension.

## Pas encore respectées

| N° | Constat | Suite |
| --- | --- | --- |
| S1 | Coque à 38 °C en usage normal et 39 °C en charge, mais 46 °C en effort intense continu, pour une limite de 45 °C | Limiter la durée des efforts intenses dans le logiciel, puis mesurer |

## À écrire, à choisir ou à faire relire

| N° | Ce qui existe | Ce qui manque |
| --- | --- | --- |
| R7 | Pistes d’apprentissage et modèles réutilisables listés | Le jumeau numérique d’entraînement et les programmes |
| F10 | Principe de la platine d’essai d’inserts | La dessiner à la fin, juste avant les pièces définitives |
| E9 | Dossier de relecture prêt | La relecture par une personne qualifiée |
| E11 | 418 contrôles électriques passés, schéma et carte comparés broche par broche | La relecture, puis les essais sur les vraies cartes |
| S4 | Plafond de 4 km/h fixé | Le réglage dans le logiciel |
| S5 | Roues coupées par la carte quand le chargeur est branché | La détection de soulèvement et de blocage, dans le logiciel |
| S7 | Fusible de 7,5 A proposé près de la batterie | Le modèle de batterie avec sa protection, et la validation du fusible |
| S9 | Modes « invités » et sommeil dans le [logiciel de la tête](head-software.fr.md), en simulation | Couper la vraie caméra et le vrai micro |

## À essayer sur les vraies pièces

| N° | Résultat calculé | Essai |
| --- | --- | --- |
| R1 | Taille, voix et regard pensés pour les enfants et les adultes | L’usage à la maison |
| R6, M5 | 96 départs couchés sur 96 relevés, sur bois et sur tapis : environ 4 s en moyenne, 13 s au pire, avec une queue plus longue de 9 cm | Refaire les chutes sur le vrai robot. Le miaulement d’appel reste à programmer |
| M2 | Chaque pièce interne est vissée ou calée dans le modèle | Vibrations et chutes, d’abord avec une batterie factice |
| M6 | Pièces dessinées d’après leurs fabricants quand la cote existe | Mesurer servos, version du moteur, haut-parleur, capteur, prises, interrupteur et bouton |
| E6, S6 | Gamelle dessinée, puis mise de côté : à reprendre plus tard, les contacts restent sur le robot. Un aimant enfermé dans le robot autorise la charge : 0 V sans robot, même mouillée et même avec une panne simple. Fond percé, bras fermé en haut | Relecture de la carte, puis essais avec de l’eau. Il reste 5 V possibles si un aimant et beaucoup d’eau sont réunis, ou si l’eau arrive pendant la charge |
| S3 | En usage normal : puce du Pi 58 °C, batterie 34 °C, plastique 45 °C. Coque fermée sans ventilateur : 82, 42 et 57 °C. Effort intense avec ventilateur en panne : environ 104, 47 et 67 °C, le Pi doit donc ralentir | Mesurer avec des sondes, et arrêter les efforts intenses si le ventilateur ne tourne plus |
| S8 | 4,3 mm entre patte et roue. Des entrées de 5 à 12 mm restent près des roues | Tiges de 5 et 12 mm sur toutes les articulations, moteurs à force réduite |

## Respectées sur les plans

| N° | Ce qui a été vérifié |
| --- | --- |
| R2 | 35 cm de haut, tout agrandi, mêmes proportions |
| R3, R4, R5 | Roues, caméra, voix, wifi et tête mobile en place ; regard, détection des visages et sons de chat [en simulation](head-software.fr.md), le reste du logiciel est à écrire |
| R8, R9, R10 | Trois étapes conservées, pièces à la taille de la MK3S, rien de commandé ni d’imprimé |
| M1, M3, M4 | Squelette porteur, joues de flanc près des roues, jeux d’emboîtement prévus |
| M7, M8, M9 | Capteur de distance monté, places réservées, boutons dans le dos. Le support de la carte d’extension est dessiné, à contrôler avec la vraie carte |
| F1 à F9 | 267 étapes de montage simulées avec les outils entiers, puis refaites avec toutes les vis en place ; 179 vis, inserts et écrous dans le modèle 3D, contrôlés un par un, coques et batterie démontables |
| E1, E2 | Câbles dessinés, et prises contrôlées avec des doigts d’adulte. Les câbles du Pi et de la carte de charge se branchent sur la carte maison avant de la poser |
| E3 | Prises de façade accessibles poitrail ouvert, et tête débranchable au cou. Pour les deux prises arrière, il faut sortir la carte maison |
| E4, E5 | Charge par USB-C dessinée, contacts de la gamelle prévus au poitrail |
| E7, E8 | Pi 5 en place, accéléromètre et gyroscope sur la carte du corps |
| E10 | 6 cartes : quatre à 4 couches, deux à 2 couches |
| S2 | Ventilateur gardé, carte de charge sur plots, écartée de la coque |
