# ADR 0002 : phrases enregistrées à l'avance

_Accepté le 24 décembre 2026_

## Contexte

Le robot doit parler sans Internet ([exigence D4](../safety-requirements.fr.md)). Dans cette version, il ne dit que quelques phrases fixes. La voix choisie est la voix française « siwis » de Piper, rendue plus aiguë.

## Décision

- Les phrases sont enregistrées sur un ordinateur par `software/brain/scripts/record_phrases.py`, et les fichiers WAV sont versionnés.
- Piper est seulement lancé comme programme séparé. Il n'est pas une dépendance du robot.

## Conséquences

- Aucun délai, aucun calcul et aucun modèle de voix sur le Raspberry Pi.
- Le code du projet reste sous MIT, alors que Piper est sous GPL-3.0. La voix demande une attribution, donnée dans `NOTICE.md`.
- Un texte modifié doit être enregistré à nouveau : un test le vérifie.
- La parole libre demandera un moteur vocal sur le robot, donc une autre décision.

## Solutions écartées

- **Piper sur le robot dès maintenant** : inutile pour des phrases fixes, et sa vitesse sur le Pi 5 n'est pas mesurée.
- **Voix du système d'exploitation** : différente sur chaque ordinateur.
- **Voix « tom » de Piper** : données sous AGPL-3.0, trop contraignantes.
