# Robot chat : exigences de sécurité européennes

_Version du 23 décembre 2026_

## Le cadre retenu

Pour un robot fabriqué chez soi et utilisé en famille, le marquage CE n’est a priori pas obligatoire : il vise les produits mis sur le marché. Le [guide européen sur la compatibilité électromagnétique](https://ec.europa.eu/docsroom/documents/33601/attachments/1/translations/en/renditions/pdf) dit qu’un équipement construit pour son propre usage n’est pas considéré comme mis sur le marché. C’est ma lecture des textes, pas un avis juridique. Vendre le robot, ou en distribuer dans un cadre commercial, changerait la réponse.

Je propose de viser quand même le niveau de sécurité d’un **jouet électrique connecté**, sans les démarches administratives. La directive jouets couvre les moins de 14 ans.

| Texte | Ce qu’il apporte ici | Situation fin 2026 |
| --- | --- | --- |
| [Directive jouets 2009/48/CE](https://single-market-economy.ec.europa.eu/sectors/toys/toy-safety_en) | La base : mécanique, feu, chimie, électricité, hygiène | Référence actuelle |
| [Règlement jouets (UE) 2025/2509](https://www.bakermckenzie.com/en/insights/toy-safety-directive-regulation) | Chimie plus stricte, batteries moins accessibles, attention à la santé mentale | Remplace la directive le 1er août 2030 |
| [Directive radio 2014/53/UE](https://www.legislation.gov.uk/eudr/2014/53/chapter/I) | Sécurité, perturbations radio, vie privée et réseau | En vigueur |
| [Règlement cybersécurité (UE) 2024/2847](https://cms.law/en/int/legal-updates/does-the-eu-cyber-resilience-act-apply-to-your-product-scope-definitions-and-the-product-classification-system-explained) | Mises à jour et failles des produits connectés | Application complète le 11 décembre 2027 |
| [Règlement IA (UE) 2024/1689](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) | Dire clairement qu’on parle à une IA | Usage personnel exclu, repris comme bonne pratique |
| [Règlement batteries (UE) 2023/1542](https://www.ul.com/news/eu-expands-portable-battery-removability-derogations) | Batterie remplaçable, avec des exceptions pour certains jouets | Remplacement : 18 février 2027 |

## Les exigences validées

35 exigences sont retenues, dont certaines durcies ou adaptées. C1 et C2 sont retirées. « Proposition » signale un ajout sans texte de référence et « Choix du projet » une exigence modifiée lors de la validation.

### Mécanique

| N° | Exigence | Origine |
| --- | --- | --- |
| M1 | Aucun bord coupant, aucune pointe ni extrémité de fil accessible, même après une chute | EN 71-1, 4.7 et 4.8 |
| M2 | Articulations (cou, pattes, queue, oreilles) : aucun jeu où un doigt se coince. Un jeu qui laisse passer une tige de 5 mm doit aussi laisser passer une tige de 12 mm | EN 71-1, 4.10.3, étendu à toutes les articulations |
| M3 | Roues, engrenages et biellettes inaccessibles aux doigts et aux cheveux | EN 71-1, 4.10.2, étendu aux cheveux |
| M4 | Une pièce mobile bloquée par une main s’arrête ou cède sans blesser | Directive jouets ; arrêt automatique : proposition |
| M5 | Le robot résiste à une chute et aux chocs sans exposer la batterie, un fil ou une pièce coupante | EN 71-1, 8.5 et 8.7 |
| M6 | Vitesse limitée à 4 km/h, et roues coupées si le robot est soulevé. Pattes et queue restent actives pour le relever, avec une force limitée. Quand le robot est tombé, quelle que soit sa position, les roues peuvent tourner quelques secondes pour le relever, sans forcer, avec arrêt si une roue bloque ou si on soulève le robot (choix du projet) | Proposition |
| M7 | Aimants : aucun aimant puissant ne peut se détacher (indice de flux inférieur à 50 kG²mm² pour toute pièce avalable) | EN 71-1, 4.23 |

### Électricité et batterie

| N° | Exigence | Origine |
| --- | --- | --- |
| E1 | Jamais plus de 24 V continus dans le robot | Directive jouets, annexe II, partie IV |
| E2 | Alimentation secteur séparée du robot, avec un chargeur USB-C du commerce marqué CE | Directive jouets (transformateur non intégré) ; type de chargeur : proposition |
| E3 | Batterie dont les éléments ou le pack sont conformes à EN 62133-2, avec un rapport ou une fiche du fabricant | EN IEC 62115 |
| E4 | Protection contre la surcharge, la décharge profonde, le court-circuit et la surchauffe, indépendante du logiciel | Directive jouets (protection en cas de panne) ; détail : proposition |
| E5 | Fusible au plus près de la batterie | Proposition |
| E6 | Batterie accessible seulement avec un outil, et remplaçable | Règlements jouets et batteries |
| E7 | Un court-circuit, un moteur bloqué ou un composant en panne ne provoque ni flamme, ni fuite, ni surchauffe | EN 62115, essais de fonctionnement anormal |
| E8 | Si le logiciel plante, le robot passe dans un état sûr : moteurs coupés, protections actives | Directive jouets, annexe II, partie IV |
| E9 | Câbles éloignés des pièces mobiles, passages sans arête, connecteurs impossibles à inverser | EN 62115 ; connecteurs : proposition |
| E10 | Contacts du dock sans tension quand le robot n’y est pas, sans danger avec un objet métallique ou de l’eau renversée (choix du projet) | Exigence de sécurité passive |
| E11 | Moteurs des roues coupés pendant la charge | Proposition |

### Chaleur et feu

| N° | Exigence | Origine |
| --- | --- | --- |
| F1 | Surfaces touchées : 45 °C maximum partout | Choix du projet, plus strict que EN 62115 |
| F2 | Compartiment de batterie qui n’entretient pas la flamme : tenue au fil incandescent à 550 °C | EN IEC 62115, 18.2 |
| F3 | Pas de fourrure, de tissu ou de mousse facilement inflammable | Directive jouets, annexe II, partie II |
| F4 | Plastique proche du Pi, des moteurs et de la batterie choisi pour ne pas ramollir à la température mesurée | Proposition |

### Matières

| N° | Exigence | Origine |
| --- | --- | --- |
| C3 | Soudure sans plomb pour les cartes sous-traitées ; libre pour les soudures faites à la maison | Choix du projet |

### Son et lumière

| N° | Exigence | Origine |
| --- | --- | --- |
| S1 | Volume limité à 80 dB(A) à 50 cm, avec des crêtes sous 110 dB(C), miaulement compris | EN 71-1, 4.20, limite la plus stricte pour un jouet posé |
| S2 | LED et écrans sans danger pour les yeux ; jamais plus de 3 flashs par seconde | Directive jouets ; clignotement : proposition |
| S3 | Capteur laser de classe 1, sans loupe ni optique ajoutée devant | EN 60825-1 et fiche du capteur |

### Radio, caméra, micro et données

| N° | Exigence | Origine |
| --- | --- | --- |
| D1 | Modules wifi et Bluetooth déjà certifiés CE, avec leur antenne d’origine | Directive radio ; moyen : proposition |
| D2 | Aucun mot de passe par défaut ni accès sans mot de passe. Administration du Pi par clé seulement (choix du projet) | EN 18031 |
| D3 | Les parents contrôlent les accès et les réglages | EN 18031-2, jouets |
| D4 | Images et sons traités à la maison, jamais envoyés vers Internet. Exception possible : un mode alarme activé volontairement | Choix du projet, dans l’esprit de la directive radio |
| D5 | Voyant visible dès que la caméra ou le micro est actif, et moyen simple de les couper | Proposition |
| D6 | Mises à jour de sécurité possibles, et aucun service inutile ouvert sur le réseau | Règlement cybersécurité |
| D7 | Le robot dit clairement qu’il est une machine, et ses réponses sont adaptées à l’âge des enfants | Règlement IA ; adaptation à l’âge : proposition |
| D8 | Pas de caméra vers la voie publique. Invités et autres personnes présentes prévenus. Mode « invités » qui coupe caméra et micro (choix du projet) | [CNIL](https://cnil.fr/fr/la-videosurveillance-videoprotection-chez-soi) |

### Notice

| N° | Exigence | Origine |
| --- | --- | --- |
| N1 | Une page de consignes : charge en présence d’un adulte, pas d’enfant de moins de 3 ans sans surveillance, que faire si la batterie gonfle ou chauffe. Une version illustrée pour les enfants (choix du projet) | EN 62115 pour la charge ; reste : proposition |

## Ce que je laisse de côté

- **Démarches de mise en vente** : marquage CE, déclaration de conformité, dossier technique, passeport numérique, essais en laboratoire.
- **ISO 13482 (robots d’assistance)** : cette norme [exclut les robots jouets](https://www.iso.org/standard/53820.html).
- **Règlement machines** : les exigences jouets couvrent déjà les risques mécaniques visés ici. Je n’ai pas vérifié en détail ses exclusions.
- **IA à haut risque** : ces obligations visent des produits mis sur le marché, et s’appliqueront aux produits comme les jouets à partir du [2 août 2028](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act).

## Limites de cette liste

Les normes en vigueur sont payantes. Les seuils chiffrés viennent d’éditions plus anciennes lisibles en ligne : EN 71-1 de 2014 et EN 62115 de 2005. Les éditions de référence sont EN 71-1:2014+A1:2018 et EN IEC 62115:2020. Les seuils de température et de bruit ainsi que les règles de charge sont donc à confirmer.

Une nouvelle EN 71-1 est [parue en janvier 2026](https://www.sgs.com/en-us/news/2026/02/safeguards-02826-en-71-1-2026-published-for-mechanical-and-physical-toy-requirements). En février 2026, elle n’était pas encore reconnue officiellement pour la directive jouets.

## Sources

- [Directive jouets, annexe II, propriétés électriques](https://legislation.gov.uk/eudr/2009/48/annex/II/division/IV/data.xht) et [annexe II complète](https://legislation.gov.uk/eudr/2009/48/annex/II/data.pdf)
- [Règlement jouets 2025/2509, texte partiel](https://consolidated-regulation.eu/regulation/regulation-eu-2025-2509-of-the-european-parliament-and-of-the-council-of-26-november-2025-on-the-safety-of-toys-and-repealing-directive-2009-48-ec/)
- EN 71-1, édition 2014
- EN 62115, édition 2005, et [projet d’amendement de l’édition 2020](https://standards.iteh.ai/catalog/standards/clc/33c8b68b-a060-4c06-8169-147f9ab625eb/en-iec-62115-2020-prab-2026)
- [Essais de batterie IEC 62133-2](https://www.batterydesign.net/legislation-rules-and-regulations/iec-62133-2/)
- [Reconnaissance des normes EN 18031, décision (UE) 2025/138](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202500138)
- [Limites REACH pour les articles d’enfants, résumé SGS](https://www.sgs.com/-/media/sgscorp/documents/corporate/brochures/sgs-cp-reach-applicable-to-juvenile-products-en.cdn.en.pdf)
- [Fiche du capteur VL53L5CX](https://cdn.sparkfun.com/assets/6/e/3/0/6/vl53l5cx-datasheet.pdf)
- [Règlement IA, article 2](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-2)
