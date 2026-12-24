# Montage et entretien du robot chat

_Version du 22 décembre 2026_

Le robot, haut de 35 cm, se monte en dix étapes, avec un test à la fin de chaque module électronique. Les coques viennent en dernier, et tous les connecteurs du corps restent accessibles par l’avant.

## Accès pour l’entretien

Le câblage s’atteint en dégrafant le collier et en retirant deux vis. Avant toute ouverture : robot arrêté avec le bouton marche/veille, interrupteur général du dos coupé, USB-C débranché, robot hors du dock.

| Pour atteindre | On retire | Vis |
| --- | --- | --- |
| Batterie | La trappe, sous le ventre | 2 |
| Connecteurs, carte maison, haut-parleur, capteur de distance | Le collier (clip), puis le poitrail vers l’avant, pattes relevées | 2 |
| Écrans, caméra, carte de tête | Le masque, avec 2 vis par l’arrière. Pour la carte de tête, aussi les oreilles, leurs moyeux et le crâne | 2, ou 8 pour la carte |
| Tête entière | Le poitrail et la prise du cou, puis la nappe côté caméra (elle reste sur le Raspberry Pi), les oreilles et leurs moyeux, le crâne, le masque et les vis de l’étrier | 16 |
| Raspberry Pi, boutons du dos | Le poitrail, puis la queue, puis la coque du dos vers l’arrière | 6 |
| Hanche et ses deux servos | Comme le Raspberry Pi, puis les roues, les pattes, les joues de flanc, les moteurs, la vis de la biellette et les deux axes | 29 |

La coque du dos est la seule qui oblige à démonter autre chose : la queue, tenue par une vis de chaque côté. Les boutons restent sur le châssis, rien n’est à débrancher.

## Ordre de montage

On ne passe au module suivant que si le test du module en cours est bon. La batterie n’arrive qu’à la fin : tous les essais se font sur une alimentation de table à courant limité.

Toutes les vis, tous les inserts et les écrous sont dans le [modèle 3D](../hardware/mechanical/robot/), avec leur vraie longueur et leur vraie tête. La forme de la tête compte : ne pas remplacer une vis fraisée ou bombée par une vis à tête cylindrique.

1. **Châssis, à l’envers sur la table.** Poser les inserts. Préparer 4 entretoises de 45 mm : une 30 mm femelle-femelle et une 15 mm mâle-femelle vissées bout à bout, avec du frein-filet. Les visser, 30 mm contre le châssis, avec des vis M3 x 8 à tête fraisée, noyées de 0,2 mm : une tête haute empêcherait les servos de pattes de plaquer. Poser les deux servos de pattes et leur bride (2 vis M3 x 10 à tête fraisée chacune, pour laisser passer la carte), puis **brancher leur câble**. Poser le servo de queue, déjà équipé de sa manivelle (4 vis M3 x 6 sur la table, puis 2 vis M2 par la gauche), puis **brancher son câble**. Laisser les deux bouts libres dépasser vers l’avant. Test : chaque servo répond à son numéro.
2. **Cadre de batterie et carte maison.** Mesurer d’abord les tensions de la carte sur la table, puis y brancher le câble du Raspberry Pi et celui de la carte de charge : ces deux prises seront cachées ensuite. Visser le cadre (2 vis de chaque côté). Glisser la carte par l’avant, sa partie arrière dans les rainures du cadre, puis 2 vis M2,5 x 8 à des hauteurs différentes. **Brancher** ensuite les câbles des pattes et de la queue, la sonde de batterie, puis le fil de batterie, dont le bout libre reste vide sous un capuchon isolant.
3. **Hanche.** Sur la table : biellette dans le flanc droit de la hanche (rondelle, vis M3 x 8 à tête bombée), servo de bascule (3 vis M2) et moyeu de queue (4 vis M3 x 6, tournevis tout droit). Glisser la hanche entre les bras du châssis, enfiler un axe de chaque côté (2 vis M3 x 8 à tête bombée par axe, sinon la coque du dos frotte dessus), puis relier la biellette à la manivelle : bague lisse, rondelle, vis M3 x 10 à tête bombée par le trou du flanc droit. **Brancher le servo de bascule** sur celui de queue. Test : la hanche monte et descend sans point dur.
4. **Moteurs-roues, un côté après l’autre.** Sur la table : 1 insert M3 dans la platine pour la joue de flanc, câble fourni branché sur le moteur, puis platine vissée (3 vis autotaraudeuses 2,5 x 10 pour plastique). Accrocher la platine en bas du châssis et la bloquer par 2 vis M3 en haut (M3 x 10 dans l’insert, M3 x 6 dans l’écrou). **Brancher le moteur sur la carte**, puis passer à l’autre côté. Test : chaque roue tourne.
5. **Raspberry Pi, châssis à l’endroit.** Visser le Pi (4 vis), **brancher la nappe caméra, la réglette avec son ampli collé dessous, puis le câble qui vient de la carte**, attaché dans la fente avant. La nappe est en une seule pièce de 300 mm : clipser ici son bout étroit (11,5 mm), contacts vers les prises réseau, et laisser le bout large libre, debout. La plier une fois, en boucle souple, pour l’amener devant. Sur la table, poser 3 inserts M3 dans l’étagère, puis le ventilateur, étiquette vers l’extérieur, et son conduit (3 vis M3 x 16). Visser la carte de charge sur son support, prise tournée vers l’avant (4 vis M2,5 x 8), emboîter le pion du support dans le châssis, à gauche du Pi, le bloquer (1 vis M3 x 8), puis brancher par l’avant le câble qui attend, venu de la carte maison. Tenir l’étagère au-dessus des entretoises, brancher le câble de tête et le ventilateur sur la réglette pendant que la main passe encore. Enfiler la nappe dans la fente à l’avant de l’étagère, puis poser l’étagère et la visser (4 vis M3 x 8), en écartant la nappe à la main pour le tournevis. Test : le Pi démarre, rejoint le wifi, et l’air sort par la droite.
6. **Boutons, haut-parleur, capteur.** Chacun est préparé sur la table, vissé, puis **branché aussitôt** :
   - platine des boutons à l’arrière (fils déjà soudés, 2 vis M3 x 16), fils passés sous les servos jusqu’à la prise 5 points ;
   - haut-parleur dans son support (barrette, 2 vis M2,5 x 10) et capteur de distance sur le sien (2 vis M2 x 8), fixés ensemble par 2 vis M3 x 12. La petite prise en ligne du haut-parleur se branche devant, tenue en main.
7. **Tête, déjà testée sur son socle de bureau.** Remonter le servo de cou et sa bride (2 vis), **poser la prise du cou et descendre son câble jusqu’à la carte**. Descendre le cou autour de la nappe, dont le bout large de 16 mm traverse la fente, puis le visser (4 vis M3 x 6 par le dessus), puis le servo de tête (2 vis M2 dans chaque flanc) et **brancher son câble**. Descendre le châssis de tête autour de la nappe (3 vis M3 x 6 de chaque côté), **clipser la nappe sur la caméra, contacts vers la carte, puis passer le câble du cou derrière elle et le brancher**, puis fermer masque et crâne (2 vis). Pour chaque oreille : visser le moyeu sur l’axe avec la vis fournie avec le servo, enfiler l’oreille, puis la bloquer par 2 vis M2 x 6 à l’arrière.
8. **Coque du dos, joues, queue.** La coque glisse depuis l’arrière (2 vis M3 x 10 par-dessous, comme pour le poitrail ; les 4 inserts des colonnes en biais du cadre doivent être enfoncés de 1,6 mm sous le bord bas, sinon ils écartent la coque) ; **brancher aussitôt les fils du collier et de la caresse**. Glisser une joue de flanc de chaque côté, par l’avant, languette sous le bord du dos, puis 1 vis M3 x 6. Sur la table, finir la queue : le bout s’emboîte de 18 mm dans la base (1 vis M3 x 8 de chaque côté), puis le patin se visse par le dessous (M3 x 12). Emboîter la queue dans son moyeu, méplat vers le haut, jusqu’à ce que l’épaulement touche, puis une vis M3 x 8 de chaque côté.
9. **Poitrail et collier.** Visser le porte-prises (prise USB-C, trois contacts, aimant de 6 x 12 mm glissé par l’arrière et collé sur la table) dans le cadre, 2 vis M2,5 x 10, et brancher son câble. Il vient seulement maintenant, car il gêne l’accès à la rangée basse de prises. Test : interrupteur coupé, aucune tension après la carte. Vérifier qu’aucun câble n’est pincé, glisser le poitrail par l’avant (2 vis par-dessous), puis brancher et clipser le collier, ouverture vers l’arrière.
10. **Pattes, roues, batterie.** Présenter chaque patte par l’avant, puis la pousser sur son axe : le moteur empêche de la glisser par le côté (3 vis M3 x 6 au fond des puits). Préparer chaque roue sur la table : 3 inserts, 3 vis sans tête M3 x 25 à ras, le pneu, puis le cabochon (3 vis M3 x 10 par l’intérieur). Coucher le robot, tourner la roue jusqu’à ce que ses 13 nervures entrent dans les creux du moteur, puis serrer les 3 vis sans tête à travers le pneu, avec une clé de 1,5 mm. La batterie vient en tout dernier : faire descendre ses fils dans une des deux encoches du cadre, à gauche ou à droite selon le bout d’où ils sortent, écarter le câble de la carte, puis fermer la trappe (2 vis).

**Clipser la nappe.** Aux deux bouts, rien n’est soudé : tirer doucement le loquet, glisser la nappe bien droite jusqu’au fond, repousser le loquet ([méthode de Raspberry Pi](https://www.raspberrypi.com/quickstart/raspberry-pi-camera-module-3/)). Toujours Raspberry Pi éteint. Ne jamais marquer un pli net.

La première étape du projet est la [tête sur son socle de bureau](../hardware/mechanical/head-stand/). Le Raspberry Pi, son étagère et le servo de cou passeront ensuite tels quels du socle au corps, car les trous sont les mêmes.

## Gamelle de recharge

Mise de côté pour l’instant : les contacts restent sur le robot, la gamelle sera reprise plus tard. Le montage a été simulé en 3D. La carte doit d’abord être relue par une personne qualifiée.

1. **Carte, sur la table.** Souder les douilles des trois broches à la bonne hauteur : 10,9 mm devant la carte pour les deux broches extérieures, 9,4 mm pour celle du milieu. Vernir la carte, sauf les broches et la prise. Test : 0 V sans aimant.
2. **Bras.** Poser 4 inserts M3, 2 dessous et 2 derrière. Glisser la carte par l’arrière, broches dans leurs nez, puis 4 vis M2,5 x 6.
3. **Câble USB-C.** Le brancher et le faire sortir en bas.
4. **Capot.** Le glisser sous le bord du toit, puis 2 vis M3 x 8.
5. **Socle.** Poser le bras dessus, puis 2 vis M3 x 8 par le dessous. Attacher le câble avec un collier de serrage. Test : gamelle mouillée sans robot, toujours 0 V.

## Détrompeurs de la tête

Chaque montage à l’envers a été essayé dans le modèle 3D de la [tête sur son socle](../hardware/mechanical/head-stand/).

| Pièce | Ce qui empêche l’erreur |
| --- | --- |
| Pont du socle | Une colonne décalée : 2 trous sur 4 seulement s’alignent à l’envers |
| Raspberry Pi | Un plot bloque les prises USB |
| Étagère du cou | Écarts de trous différents devant et derrière |
| Servo de cou | Sa bride ne descend pas si le palonnier est derrière |
| Servo de tête | Un bossage de l’étrier refuse le palonnier à gauche |
| Carte de tête | Deux trous décalés |
| Caméra | Le masque ne ferme pas si elle est tête en bas |
| Coque avant du socle | Ses fentes ne vont que devant |

Les oreilles ont un tenon décalé : une oreille gauche ne va pas sur un moyeu droit. Deux pièces n’ont qu’un repère visuel : le cou sur son palonnier (fente vers l’avant) et l’adaptateur de servos (prise vers l’arrière).

## Tenue des pièces internes

Chaque composant a été poussé dans les six directions dans le modèle 3D. Tout ce qui pouvait bouger a reçu une butée, une vis ou un logement.

| Pièce | Ce qui la tient |
| --- | --- |
| Batterie | Cadre autour, trappe dessous, deux butées dessus, mousse de 1 mm. Logement dessiné pour un pack de 70,1 x 55,5 x 19,2 mm |
| Carte maison | Rainures du cadre pour la partie arrière, 2 vis M2,5 pour la partie avant |
| Haut-parleur | Deux glissières, une barrette vissée dessus, support tenu par 2 vis M3 |
| Prise USB-C et contacts | Porte-prises vissé au cadre : deux butées derrière la platine USB-C encaissent les poussées |
| Servo de queue | Joues, retours arrière et 2 vis M2 |
| Servo de bascule de queue | Rails, butée et 3 vis dans la hanche |
| Hanche | Deux axes de 8 mm, chacun vissé au châssis par 2 vis M3 ; une biellette la relie au servo de queue |
| Queue | Tenon à méplat dans un moyeu vissé au servo (4 vis M3), une vis M3 de chaque côté |
| Bout de queue | Tenon à méplat de 18 mm dans la base, une vis M3 x 8 de chaque côté |
| Patin de queue | Centré par un téton, une vis M3 x 12 par le dessous, tête enfoncée de 6 mm ; à remplacer quand il est usé |
| Joues de flanc | Languette sous le bord de la coque du dos, disque du moteur au milieu, une vis M3 dans la platine. Elles restent en place quand on retire le poitrail |
| Interrupteur et bouton du dos | Clips pour l’un, écrou pour l’autre, sur une platine vissée au châssis par 2 vis M3 |
| Servos de pattes | Bride et butée centrale ; 1 mm de jeu côté extérieur, à caler avec un patin |
| Prise du cou (boîte beige) | Deux clips sur l’étagère, à écarter pour la sortir |
| Capteur de distance | 2 vis M2 sur un support vissé au châssis : le poitrail se retire sans le débrancher |
| Moteurs-roues | 3 vis autotaraudeuses sur la platine, deux crochets et 2 vis M3 au châssis. La roue est entraînée par 13 nervures et retenue par 3 vis sans tête |
| Carte de charge | 4 vis M2,5 sur des plots de 5 mm, qui l’écartent du plastique ; support tenu par un pion et une vis M3 dans le châssis |
| Faisceaux | Colliers de serrage dans les fentes du châssis. Le ventilateur est serré par son conduit, 3 vis M3 dans l’étagère ; l’ampli est collé et attaché sous la réglette |

Dans la tête, chaque servo d’oreille pose ses deux pattes percées sur une platine de l’étrier, avec 1 vis par patte. Le crâne n’est pas vissé au châssis : sa languette passe sous le front et 2 vis M3 x 10 le serrent sur le masque. Les deux coques enferment alors le châssis de tête. Contre les vibrations : inserts laiton dans le plastique, frein-filet moyen seulement sur les vis métal contre métal (il peut fissurer certains plastiques), contrôle des vis après la première heure de roulage.

## Règles de câblage

- **Presque rien n’est soudé entre deux modules.** Chaque liaison passe par un connecteur. Deux exceptions, faute de place : les fils des écrans sur la carte de tête et ceux de l’ampli sur la réglette.
- **Connecteurs détrompés, de tailles différentes.** Deux câbles voisins ne peuvent pas être intervertis.
- **Même repère aux deux bouts** de chaque câble, et gravé sur la carte.
- **Une seule zone de branchement** : la rangée de connecteurs, face au poitrail ouvert.
- **Du mou là où on débranche** : environ 5 cm de réserve, rangée dans un guide.
- **Des câbles achetés tout faits** quand ils existent, pour limiter le sertissage.

Le rôle de chaque broche est dans le dossier « Cartes électroniques du robot chat », et la liste des câbles dans le [Plan de câblage du robot chat](wiring.fr.md).

## À valider avant d’imprimer le corps

Le retrait des coques, de la trappe et de la batterie a été vérifié dans le modèle 3D, pas sur des pièces réelles.

- [ ] Essai du passage du tournevis sur les pièces imprimées (simulé pour le châssis, la carte et la tête)
- [ ] Version du moteur-roue (la roue est dessinée pour celle du plan de juillet 2025, diamètre 74,5 mm), pattes et vis d’axe des servos d’oreilles, aimant et cosses du haut-parleur, à relever sur les pièces reçues ; place pour les prises des servos, à vérifier
- [ ] Platine USB-C (dessinée d’après les cotes de la Pololu 2585), contacts, batterie et sortie de ses fils : à mesurer sur les pièces reçues
- [ ] Biellette et axes de hanche en plastique imprimé : jeu et tenue à l’effort, à essayer avant le montage complet
- [ ] Interrupteur et bouton du dos : clips, épaisseur de platine admise et longueurs, à relever sur les pièces reçues
- [ ] Hauteur des trous et de la puce du capteur de distance, à relever ; support de la carte d’extension (V2), dessiné sur l’étagère, 2 vis M2,5 x 6, à contrôler avec la vraie carte
- [ ] Essai de roulage et de secousses, puis contrôle des vis
- [ ] Batterie et circuit de charge, à faire relire par une personne qualifiée
