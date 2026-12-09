# SafeBox – Coffre sécurisé intelligent

**Cours :** 420-314 – Programmation de plateformes embarquées (Automne 2026), Cégep Marie-Victorin
**Équipe :** Akli Tamani, Alphousseiny Konaté
**Plateforme :** Arduino Nano ESP32 (ABX00083), MicroPython

## But du projet

SafeBox est un petit coffre-fort qui s'ouvre avec un code à 4 chiffres entré à l'aide d'une molette. Il protège des objets personnels dans un espace partagé : il se verrouille avec un servomoteur, bloque la saisie après 3 mauvais codes et déclenche une alarme si quelqu'un passe la main dans le coffre alors qu'il est verrouillé.

## Fonctions principales

- **Ouverture par code** : on tourne la molette pour choisir chaque chiffre et on appuie pour le valider. Le bon code (1 2 3 4 par défaut) ouvre le loquet.
- **Verrouillage** : un appui long sur la molette referme le loquet.
- **Protection contre la force brute** : après 3 mauvais codes, la saisie est bloquée 30 s.
- **Détection d'effraction** : le PIR, placé dans le coffre, déclenche l'alarme s'il détecte un mouvement pendant que le coffre est verrouillé. Seul le bon code l'arrête ; 3 mauvais codes pendant l'alarme bloquent aussi la saisie 30 s.
- **Affichage** : l'écran OLED montre le code saisi, les essais restants et les messages ; la matrice 8x8 montre une icône (cadenas fermé, ouvert, croix, alerte).
- **Robustesse** : autotest au démarrage, reconnexion automatique de l'OLED, le coffre continue de fonctionner si un affichage est débranché.

## Livrables

- [Livrable 1 : plan de projet](docs/L1-SafeBox-Plan-de-projet.docx) (version remise le 25 novembre)
- [Livrable 1, version 2 : plan mis à jour](docs/L1-SafeBox-Plan-de-projet-v2.docx) (2 décembre : changements, scénarios, itérations)
- Livrable 2 : tests séparés des composants dans [`src/tests/`](src/tests/)
- Livrable 3 : système intégré (machine à états, gestion non bloquante) dans [`src/`](src/)

| Test | Composant | Responsable |
|---|---|---|
| `test_oled.py` | Écran OLED SSD1306 (composant nouveau) | Akli |
| `test_servo.py` | Servomoteur SG90 | Akli |
| `test_buzzer.py` | Buzzer actif | Akli |
| `test_encoder.py` | Encodeur rotatif (molette) | Akli |
| `test_i2c.py` | Diagnostic du bus I2C (recherche de l'OLED) | Akli |
| `test_pir.py` | Détecteur de mouvement PIR | Alphousseiny |
| `test_matrix.py` | Matrice DEL 8x8 | Alphousseiny |
| `test_ldr.py` | Photorésistance (retirée du projet final, voir « Changements ») | Alphousseiny |

## Matériel

| Composant | Rôle |
|---|---|
| Arduino Nano ESP32 (ABX00083) | Microcontrôleur |
| Encodeur rotatif KY-040 avec bouton | Saisie du code, verrouillage (capteur accepté comme analogique par l'enseignant) |
| Détecteur de mouvement PIR (Keyestudio) | Capteur numérique : mouvement dans le coffre |
| Écran OLED 0,91" 128x32 (SSD1306, I2C 0x3C) | Affichage principal — **composant nouveau** |
| Matrice DEL 8x8 (HT16K33, I2C 0x70) | Icônes d'état |
| Servomoteur SG90 | Loquet (sortie PWM 50 Hz) |
| Buzzer actif (Keyestudio) | Bips et alarme (sortie numérique) |
| Condensateur électrolytique (facultatif) | Stabilise l'alimentation 5 V du servo |

Pilote externe : `src/lib/ssd1306.py` (pilote officiel de micropython-lib).

## Branchements

| Composant | Signal | Broche ESP32 | Alimentation |
|---|---|---|---|
| Encodeur | CLK / DT / SW | D2 / D3 / D4 | 3V3 |
| OLED | SDA / SCL (SCK) | A4 / A5 (bus I2C 0) | 3V3 |
| Matrice 8x8 | SDA / SCL | A6 / A7 (bus I2C 1) — A4 / A5 aussi accepté | comme à l'E2 |
| Servo SG90 | orange (signal) | D5 | VBUS (5 V), fil rouge |
| Buzzer actif | S | D6 | VBUS (5 V) pour plus de volume |
| PIR | S (OUT) | A2 | VBUS (5 V) |

Toutes les masses sont communes (GND). Seuls le servo et le PIR sont sur VBUS : l'OLED ne doit jamais être branché en 5 V. Le programme cherche l'OLED et la matrice sur les deux bus I2C et prend celui où ils répondent.

## Installation

1. Installer VS Code et l'extension **Pymakr**.
2. Flasher MicroPython sur l'Arduino Nano ESP32 (si ce n'est pas déjà fait).
3. Cloner le dépôt : `git clone https://github.com/L3gendairy/safebox-420-314-A26.git`
4. Ouvrir le dépôt dans VS Code. Le dossier `src/` est un projet Pymakr nommé **SafeBox**.
5. Brancher la carte en USB, puis dans Pymakr : **Connect device**, puis **Sync project to device** (copie `src/` sur la carte, `lib/` compris).
6. Dans le terminal Pymakr, appuyer sur **Ctrl+D** pour redémarrer la carte.

Une fois les fichiers sur la carte, SafeBox démarre seul à chaque mise sous tension (alimentation USB), même sans ordinateur.

## Utilisation

**Démarrage.** La carte fait un autotest et l'affiche dans la console (OLED, matrice, molette), puis l'écran affiche `Autotest OK` et le coffre passe à l'état `FERMÉ`. Le PIR a besoin de 30 s pour se stabiliser : l'alarme n'est pas active pendant ce délai.

**Ouvrir le coffre.**

1. Tourner la molette : l'écran affiche `Code: 0 _ _ _`.
2. Tourner jusqu'au chiffre voulu, puis appui court pour le valider. Recommencer pour les 4 chiffres.
3. Avec le bon code, le servo tourne à 90°, la matrice affiche le cadenas ouvert et l'écran `Ouvert`.
4. Refermer la porte, puis **appui long** (1 s) : le servo revient à 0°.

Un appui long pendant la saisie efface les chiffres entrés.

**Mauvais code.** Chaque mauvais code enlève un essai (`Essais: 2`, puis `1`). Au 3ᵉ, le coffre passe à l'état `BLOQUÉ` pendant 30 s, la molette est ignorée, puis les 3 essais sont rétablis.

**Effraction.** Si le PIR détecte un mouvement pendant que le coffre est verrouillé, le buzzer sonne et l'écran affiche `EFFRACTION !`. Tourner la molette puis entrer le bon code arrête l'alarme ; le coffre reste verrouillé et les essais reviennent à 3. Trois mauvais codes pendant l'alarme bloquent la saisie 30 s (l'alarme continue).

**Mode test.** Dans `src/main.py`, `TEST = "test_servo"` (ou un autre nom de `tests/`) lance seulement ce test ; `TEST = None` lance le coffre.

### États du coffre

| État | Servo | Ce que fait le coffre |
|---|---|---|
| `FERMÉ` | 0° (verrouillé) | Au repos, écran éteint, attend la molette |
| `SAISIE` | 0° | Lecture du code, essais restants affichés |
| `OUVERT` | 90° | Coffre ouvert ; appui long pour verrouiller |
| `BLOQUÉ` | 0° | 30 s de blocage après 3 mauvais codes |
| `ALARME` | 0° | Effraction : buzzer, seul le bon code l'arrête |

### Organisation du code (`src/`)

| Fichier | Rôle |
|---|---|
| `main.py` | Autotest, création des modules, boucle principale ; arrêt propre avec Ctrl+C |
| `safebox.py` | Machine à états : seul module qui décide |
| `config.py` | Broches, code par défaut, délais |
| `encoder.py` | Molette (rotation lue par interruption, appui court ou long) |
| `display.py` | OLED (reconnexion automatique) |
| `matrix.py` | Matrice 8x8 (icônes) |
| `lock.py` | Servo (angle → impulsion PWM) |
| `feedback.py` | Buzzer (bips et alarme non bloquants) |
| `presence.py` | PIR (délai de stabilisation au démarrage) |

Aucun `sleep()` long n'est utilisé dans la boucle : tous les délais (bips, blocage, messages) sont gérés avec `ticks_ms()` et `ticks_diff()`.

## Limites connues

- **Code fixe** : le code 1234 est défini dans `config.py`. Le changement de code par l'utilisateur (mode administrateur, prévu au plan) n'est pas implanté.
- **Pas de reverrouillage automatique** : il faut un appui long pour verrouiller ; le verrouillage après 10 s sans mouvement (prévu au plan) n'est pas implanté.
- **Le coffre ne sait pas si la porte est fermée** : depuis le retrait de la photorésistance, rien ne détecte la porte. Il faut la refermer avant l'appui long, sinon le pêne ne s'engage pas.
- **PIR** : il détecte le mouvement et non la présence, et il lui faut 30 s pour se stabiliser au démarrage.
- **OLED** : la police intégrée n'a pas d'accents (`Code refuse`, `BLOQUE`).
- **Servo** : sans le condensateur, un pic de courant au démarrage du servo peut faire redémarrer la carte.
- **Sécurité** : le code est stocké en clair sur la carte ; ce coffre est un prototype pédagogique.

## Changements depuis le plan (L1)

- **Photorésistance retirée.** Le PIR est déplacé à l'intérieur du coffre et détecte l'effraction.
- **Encodeur rotatif** : compté comme capteur analogique, avec l'accord de l'enseignant (2 décembre 2026). Il réveille aussi le coffre.
- **Composant nouveau : écran OLED SSD1306** (la matrice 8x8 avait déjà été vue en classe).
- **DEL RGB retirée** : l'état est indiqué par l'OLED, la matrice et le buzzer.
- **Code par défaut : 1 2 3 4.**
- **État VEILLE renommé FERMÉ** : c'est l'état de base du coffre verrouillé.

## Utilisation de l'IA

L'équipe a utilisé l'assistant IA **Claude** (Anthropic) pendant le projet pour :

- rédiger et mettre en forme le plan de projet (livrable 1) et ce README ;
- proposer des idées de projet, la machine à états et les scénarios ;
- écrire une partie du code (modules du coffre et tests), que l'équipe a testé sur la carte, corrigé et intégré ;
- diagnostiquer des problèmes de branchement (bus I2C de l'OLED, broches de l'encodeur).

Les choix de conception (retrait de la photorésistance, PIR dans le coffre, code par défaut, règles d'essais), le montage, les tests sur le matériel et la maquette ont été faits par l'équipe. Chaque membre doit pouvoir expliquer et modifier l'ensemble du code.
