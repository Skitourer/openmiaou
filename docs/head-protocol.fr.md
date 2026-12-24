# Messages entre le Raspberry Pi et la carte de tête

Liaison série à 115 200 bits par seconde, 8 bits de données, sans parité, 1 bit d'arrêt, sur le câble de tête à 4 fils ([câblage](wiring.fr.md)). Écrite deux fois, dans `software/brain/src/openmiaou/head_link.py` et `software/head-board/components/head_core/src/protocol.cpp`. Les mêmes messages d'exemple sont testés des deux côtés.

## Trame

1. Le message, avec l'octet de poids faible de chaque nombre en premier.
2. Son CRC-16/CCITT-FALSE, octet de poids faible en premier.
3. Les deux sont codés en COBS (Consistent Overhead Byte Stuffing), qui supprime tous les zéros.
4. Un zéro marque la fin.

Un message abîmé est ignoré, et le zéro suivant suffit pour repartir. Les messages de démarrage de l'ESP32-S3, envoyés sur le même fil, sont ignorés de la même façon.

## Visage, du Pi vers la tête

18 octets une fois codé, envoyé 30 fois par seconde.

| Octet | Contenu | Unité |
| --- | --- | --- |
| 0 | Type, `0x01` | |
| 1 | Numéro d'ordre, de 0 à 255 puis de nouveau 0 | |
| 2, 3 | Yeux, gauche et droite. Positif vers la gauche du robot | 0,01°, signé |
| 4, 5 | Yeux, haut et bas. Positif vers le haut | 0,01°, signé |
| 6 | Ouverture de la paupière du haut | 1/255 |
| 7 | Ouverture de la paupière du bas | 1/255 |
| 8 | Taille de la pupille | 1/255 |
| 9, 10 | Oreille gauche, positif vers l'extérieur | 0,01°, signé |
| 11, 12 | Oreille droite, positif vers l'extérieur | 0,01°, signé |
| 13 | Bit 0 : la caméra ou le micro peuvent fonctionner | |

## État, de la tête vers le Pi

9 octets une fois codé, envoyé environ 17 fois par seconde.

| Octet | Contenu |
| --- | --- |
| 0 | Type, `0x81` |
| 1 | Numéro d'ordre du dernier visage reçu |
| 2 | Bit 0 : tête caressée. Bit 1 : liaison perdue |
| 3, 4 | Messages refusés depuis le démarrage, 65 535 au plus |

Un message dont le sens change prend un nouveau numéro de type, pour qu'un ancien programme le refuse.
