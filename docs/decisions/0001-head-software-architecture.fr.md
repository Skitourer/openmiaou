# ADR 0001 : architecture du logiciel de la tête

_Accepté le 24 décembre 2026_

## Contexte

La première version porte sur le regard, les émotions et la voix ([exigence R4](../requirements.fr.md)). Un Raspberry Pi 5 décide, et une carte ESP32-S3 dans la tête pilote les yeux, les oreilles et le toucher ([cartes électroniques](../electronics.fr.md)). Aucune pièce n'est encore achetée : tout doit fonctionner sans matériel.

## Décision

- **Python sur le Raspberry Pi** (`software/brain`), avec la seule bibliothèque standard à l'exécution. Une unique fonction pure reçoit les perceptions et renvoie la pose, le visage et la voix.
- **C++ sur la carte de tête**, dans un changement ultérieur. Il dessine les yeux et bouge les oreilles.
- **Un simulateur dans une page web**, servi par Python sur cet ordinateur seulement, en JavaScript simple sans étape de construction.
- **Traductions dans un fichier JSON par langue**, lu par Python comme par la page.

## Conséquences

- Tout le comportement est testé sans matériel, sans réseau et sans attendre le temps réel.
- Deux langages à entretenir, et un protocole série à définir entre eux.
- Les fichiers JSON n'ont pas de règles de pluriel. À revoir si un texte en a besoin.

## Solutions écartées

- **MicroPython sur la carte de tête** : un seul langage, mais des yeux probablement moins fluides sur deux écrans. Non mesuré.
- **Tout le comportement sur la carte de tête** : la vision et la voix ont besoin du Pi.
- **gettext** : des fichiers compilés et un outil à installer, plus un second mécanisme pour la page.
- **ROS 2** : trop lourd pour une tête et un ordinateur.
