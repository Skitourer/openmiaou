# ADR 0003 : outils et messages de la carte de tête

_Accepté le 24 décembre 2026_

## Contexte

La carte de tête pilote deux écrans, deux oreilles et une pastille tactile en C++ ([ADR 0001](0001-head-software-architecture.fr.md)). Son programme doit pouvoir être testé avant que la carte existe, et rester sûr si le Raspberry Pi ne répond plus.

## Décision

- **ESP-IDF 6.0.3**, l'outil officiel d'Espressif, et son pilote officiel d'écran GC9A01 (Apache-2.0).
- **Logique séparée du matériel**, dans `head_core`, compilée telle quelle sur un ordinateur et testée avec GoogleTest.
- **Messages binaires** avec contrôle d'erreur, codés en COBS ([description](../head-protocol.fr.md)).
- **Yeux dessinés ligne par ligne**, sans garder d'image complète.

## Conséquences

- Le simulateur peut montrer les yeux dessinés par le vrai code.
- Les messages sont écrits deux fois, en Python et en C++. Des exemples communs détectent une différence.
- ESP-IDF est lourd à installer : environ 2 Go à télécharger. Il ne sert que pour programmer la carte.

## Solutions écartées

- **Arduino** : plus simple pour commencer, mais plus difficile à tester automatiquement.
- **Messages texte (JSON)** : lisibles, mais plus longs et sans détection d'erreur.
- **LVGL** : une bibliothèque d'interface complète, surdimensionnée pour deux yeux.
