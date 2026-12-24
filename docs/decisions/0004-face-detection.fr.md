# ADR 0004 : détection des visages

_Accepté le 24 décembre 2026_

## Contexte

Le robot doit regarder les gens (exigence R4), avec son propre Raspberry Pi 5 et sans envoyer d'image sur Internet (exigence D4).

## Décision

- **YuNet**, un modèle de détection de visages de 0,2 Mo (MIT), rangé dans le dépôt.
- **OpenCV** (Apache-2.0) pour le faire fonctionner, avec NumPy.
- Images de 640 × 360 pixels, environ 10 fois par seconde.
- **Détection seulement** : personne n'est reconnu, aucune image n'est gardée.
- Le simulateur peut utiliser la webcam, seulement après un clic et seulement sur le même ordinateur.

## Conséquences

- Par calcul, environ 30 ms par image sur le Pi 5, à partir des [mesures d'OpenCV](https://github.com/opencv/opencv_zoo/blob/master/benchmark/README.md) sur le même type de processeur. À mesurer.
- OpenCV pèse 35 à 65 Mo à télécharger.
- Les tests utilisent des visages dessinés, jamais une photo. Ils ne mesurent pas si les vrais visages sont bien détectés.

## Solutions écartées

- **MediaPipe** : libre aussi, mais installe OpenCV et d'autres bibliothèques inutiles ici.
- **ONNX Runtime seul** : un peu plus léger, mais il faudrait écrire la lecture des résultats du modèle.
- **Caméra IA ou accélérateur** : une pièce de plus à acheter, inutile à cette vitesse.
