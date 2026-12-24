# Logiciel de la tête

Le cerveau de la tête décide où le robot regarde, quelle émotion il montre et ce qu'il dit. Il ne fonctionne qu'en simulation pour l'instant : aucun vrai micro, écran ou servo n'est encore branché, et la seule caméra est la webcam de l'ordinateur.

![Simulateur de la tête](images/head-simulator.png)

## Essayer le simulateur

[uv](https://docs.astral.sh/uv/) est le seul outil à installer. Depuis la racine du dépôt :

```bash
cd software/brain
uv run openmiaou-simulator
```

Ouvrir ensuite <http://127.0.0.1:8765>. La page n'est accessible que depuis cet ordinateur. Les réglages sont des variables d'environnement, listées dans `software/brain/.env.example`. Pour utiliser un fichier : le copier en `.env`, puis lancer `uv run --env-file .env openmiaou-simulator`. `OPENMIAOU_LANGUAGE=fr` met le robot et la page en français.

La page joue les sons de chat et les phrases. Les phrases françaises sont enregistrées avec la voix du robot. En anglais, elles sont lues par une voix installée sur l'ordinateur, ou seulement écrites s'il n'y en a pas.

Avec le bouton de la webcam, le robot regarde la personne devant l'ordinateur. Les images vont de la page au programme sur le même ordinateur, servent aussitôt et ne sont jamais enregistrées. Le mode invités et le sommeil éteignent la webcam, et seul un nouveau clic la rallume.

Pour voir les yeux vraiment dessinés par la carte de tête, compiler son [aperçu](head-board.fr.md) et définir `OPENMIAOU_HEAD_PREVIEW`.

## Fonctionnement

```mermaid
flowchart LR
  IN[Perceptions<br/>personne, bruit, parole,<br/>caresse, commande] --> PRIV{Caméra et<br/>micro autorisés ?}
  PRIV -- non : toucher et commandes seulement --> MOOD
  PRIV -- oui --> MOOD[Humeur<br/>plaisir, énergie]
  MOOD --> FACE[Visage<br/>paupières, pupilles, oreilles]
  MOOD --> GAZE[Regard<br/>les yeux, puis le cou]
  PRIV --> VOICE[Voix<br/>sons, phrases]
```

Chaque pas prend les perceptions et le temps écoulé, et renvoie l'état complet de la tête. Avec la même graine, les mêmes entrées donnent le même comportement.

| Module | Rôle |
| --- | --- |
| `limits` | Limites strictes des articulations, vitesses, clignements et sons |
| `privacy` | Modes sommeil et invités |
| `emotion` | Calme, content, curieux, surpris, effrayé, somnolent, endormi |
| `expression` | Paupières, pupilles, oreilles et clignements |
| `face_detector` | Trouve les visages dans une image, avec [YuNet](decisions/0004-face-detection.fr.md) |
| `people` | Des visages à la personne à regarder |
| `gaze` | Les yeux partent d'abord, puis le cou suit |
| `voice`, `sounds` | Que dire, et le miaulement, le trille et le ronron calculés |
| `speech` | Phrases enregistrées à l'avance |
| `head_link` | [Messages](head-protocol.fr.md) échangés avec la carte de tête |
| `simulator` | Page web et son serveur local |

## Qui le robot regarde

- Une nouvelle personne doit être vue sur deux images de suite, au même endroit.
- S'il y a plusieurs personnes, le robot commence par celle dont le visage paraît le plus grand, puis reste avec elle.
- Il change quand un autre visage paraît 1,5 fois plus grand pendant 1 seconde.
- Un visage caché moins de 1 seconde est encore regardé.

Le robot ne reconnaît personne : il sait seulement où est un visage, et s'il paraît grand. Par calcul, il voit un visage jusqu'à environ 7 m. Les visages de profil, dans le noir ou à contre-jour restent à essayer avec la vraie caméra.

## Exigences couvertes en simulation

| N° | Ce que fait le programme | Ce qui reste |
| --- | --- | --- |
| R5 | Cou gardé entre ±70° sur les côtés, 40° vers le haut et 15° vers le bas, à 60°/s au plus | Piloter et essayer les vrais servos |
| S1 (son) | Échantillons limités à la moitié de la pleine échelle | Mesurer 80 dB(A) à 50 cm sur le vrai haut-parleur |
| S2 | Les yeux ne se ferment jamais plus de 3 fois par seconde | Vérifier sur les vrais écrans |
| D4 | Aucune image, aucun son et aucun texte ne quitte l'ordinateur | Même règle pour la reconnaissance vocale à venir |
| D5 | Point orange dans les deux yeux tant que la caméra et le micro peuvent fonctionner, et une commande de sommeil qui les coupe, webcam comprise | Couper la vraie caméra et le vrai micro |
| D7 | Le robot se présente comme un robot la première fois qu'il voit quelqu'un | Formulation pour les enfants à relire |
| D8 | Mode invités : seuls le toucher et les commandes sont utilisés. Le réveil n'y met pas fin | Couper la vraie caméra et le vrai micro |

Laissé seul, le robot devient somnolent mais jamais triste, pour que personne ne culpabilise en s'éloignant.

## Pas encore fait

- Liaison série avec la [carte de tête](head-board.fr.md) : seuls ses messages existent.
- Vrais pilotes : servos du cou, caméra, micro, haut-parleur.
- Reconnaissance vocale et parole libre : seules les phrases enregistrées peuvent être dites.
- Phrases enregistrées en anglais.
- Sens des oreilles : le modèle 3D permet 30° d'un côté et 80° de l'autre. Le programme reste entre ±30° tant que ce n'est pas vérifié sur les vraies pièces.

## Changer une phrase

Les phrases sont enregistrées à l'avance avec [Piper](https://github.com/OHF-Voice/piper1-gpl) : le robot n'a besoin ni de Piper ni de son modèle de voix. Après avoir changé un texte dans `locales/fr.json`, télécharger [la voix « siwis », qualité moyenne](https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium) (`.onnx` et `.onnx.json`) hors du dépôt, puis, depuis `software/brain` :

```bash
uv run python scripts/record_phrases.py fr chemin/vers/fr_FR-siwis-medium.onnx
```

Un test échoue tant que les enregistrements ne correspondent pas aux textes. Les écouter avant de valider.

## Contrôles

Depuis `software/brain`, les mêmes qu'en CI :

```bash
uv run ruff format --check .
uv run ruff check .
uv run pyright
uv run pytest
npm ci
npm run check
```
