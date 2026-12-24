# OpenMiaou

[English](README.md)

Un robot compagnon en forme de chat, à fabriquer soi-même, de 35 cm de haut : il est prévu
pour rouler sur deux roues, regarder, montrer des émotions et parler. Il s’imprime à la
maison et utilise des cartes électroniques sur mesure.

![Modèle 3D d’OpenMiaou](hardware/mechanical/robot/preview.png)

> **Pas encore construit en vrai. Essayez, en faisant attention !** Personne n’a encore
> construit ce robot : tous les résultats viennent de calculs et de simulations, il faudra
> donc mesurer, ajuster et corriger. Vous êtes encouragés à essayer de le construire et à
> partager vos découvertes dans les tickets (issues). Le mieux est de commencer par la
> [tête sur son socle de bureau](hardware/mechanical/head-stand) : elle n’a pas de batterie.
>
> **Attention surtout à la batterie.** La batterie au lithium, la charge et les cartes de
> puissance n’ont **pas encore été relues par une personne qualifiée**. Ne pas commander ni
> alimenter ces cartes avant cette relecture. Ce n’est pas un jouet certifié, et il ne doit
> pas être confié à des enfants dans son état actuel.

## État

| Domaine | État |
| --- | --- |
| Modèle 3D | Complet à 35 cm, contrôlé par simulation, rien d’imprimé |
| Cartes électroniques | Six cartes dessinées, relecture qualifiée à faire, rien de fabriqué |
| Logiciel | [Logiciel de la tête](docs/head-software.fr.md) et [programme de la carte de tête](docs/head-board.fr.md) en simulation : regard, émotions, voix, modes de confidentialité. Rien ne tourne encore sur du vrai matériel |

## Contenu

| Dossier | Quoi |
| --- | --- |
| [hardware/mechanical](hardware/mechanical) | Modèle 3D du robot et de sa tête sur socle de bureau |
| [hardware/electronics](hardware/electronics) | Fichiers KiCad, schémas, liste des composants et contrôles |
| [docs](docs) | Exigences, sécurité, câblage, montage, tests et liste d’achat |
| [software/brain](software/brain) | Cerveau du robot et son simulateur |
| [software/head-board](software/head-board) | Programme de la carte de tête : yeux, oreilles et toucher |
| [tools](tools) | Scripts des contrôles mécaniques, des calculs de température et des films de montage |

Commencer par les [exigences](docs/requirements.fr.md) et le
[bilan de conception](docs/design-status.fr.md).

## Licences

- Code (`software`, `scripts`, `tools`, et les scripts de `hardware/electronics/generators` et
  `hardware/electronics/validation`) : [MIT](LICENSE)
- Cartes et pièces 3D (reste de `hardware`) : [CERN-OHL-P-2.0](hardware/LICENSE)
- Documentation (`docs` et les fichiers Markdown) : [CC BY 4.0](docs/LICENSE)

Copyright 2026 Skitourer. Tout est fourni sans garantie.

## Crédits

Développé avec l’aide de Claude. Les éléments de tiers sont listés dans [NOTICE.md](NOTICE.md).
