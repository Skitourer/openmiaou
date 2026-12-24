# Programme de la carte de tête

La carte de tête (XIAO ESP32-S3 Plus) montre le visage décidé par le Raspberry Pi et signale les caresses. **Il n'a jamais tourné sur une vraie carte** : il se compile pour l'ESP32-S3, et sa logique est testée sur un ordinateur.

## Ce qu'il fait

- Dessine les deux yeux sur les écrans ronds, environ 20 images par seconde par calcul.
- Tourne les oreilles.
- Lit la pastille tactile et prévient le Pi quand la tête est caressée.
- Parle au Pi par de [courts messages vérifiés](head-protocol.fr.md). Le wifi et le Bluetooth ne sont pas utilisés.

## Sûr par défaut

Ces barrières fonctionnent même si le Pi se comporte mal. Aucune n'a été essayée sur la vraie carte.

| Situation | Réaction |
| --- | --- |
| Aucun message valide pendant 0,5 s | Oreilles relâchées, yeux calmes qui regardent devant, point orange allumé : la tête ne sait plus si la caméra et le micro fonctionnent (exigences E8 et D5) |
| Angle hors des limites | Ramené à ±30° pour les oreilles, et ralenti à 240°/s |
| Clignotement demandé aux yeux | Jamais plus de 3 fermetures par seconde (exigence S2) |
| Programme bloqué pendant 2 s | Redémarrage automatique, oreilles relâchées |

## Dossiers

| Dossier de `software/head-board` | Contenu |
| --- | --- |
| `components/head_core` | Messages, limites, dessin des yeux et détection du toucher, sans rien de propre à la carte |
| `main` | Écrans, servos, pastille tactile et port série, avec ESP-IDF |
| `host` | Tests et aperçu sur un ordinateur |

## Voir les yeux dans le simulateur

Il faut un compilateur C++ et CMake 3.25 ou plus récent. Depuis `software/head-board/host` :

```bash
cmake --preset release
cmake --build --preset release --target head_preview
```

Donner ensuite à `OPENMIAOU_HEAD_PREVIEW` le chemin du programme `head_preview` et lancer le [simulateur](head-software.fr.md). Avec Visual Studio, le programme est dans `build/release/Release`. Cela n'a pas été essayé sous Windows.

## Compiler et installer sur la carte

Avec [ESP-IDF 6.0.3](https://docs.espressif.com/projects/esp-idf/en/v6.0.3/esp32s3/get-started/index.html), depuis `software/head-board` :

```bash
idf.py build
idf.py flash monitor
```

Débrancher le câble de tête avant de brancher le câble USB, et suivre la partie D des [tests des cartes](board-tests.fr.md).

## À vérifier sur la vraie carte

- Couleurs, orientation et côtés des écrans, puis davantage d'images par seconde si les fils le permettent.
- Sens, centre et course des oreilles.
- Seuil du toucher : 48 caresses détectées sur 50, aucune fausse détection en 5 minutes.
- Luminosité des écrans.
- 10 000 messages sans erreur pendant que les oreilles bougent.

## Contrôles

Depuis `software/head-board/host`, comme en CI sous Linux :

```bash
cmake --workflow --preset sanitizers
clang-tidy -p build/sanitizers ../components/head_core/src/*.cpp preview.cpp tests/*.cpp
```
