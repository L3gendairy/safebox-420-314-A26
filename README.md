# SafeBox – Coffre sécurisé intelligent

**Cours :** 420-314 – Programmation de plateformes embarquées (Automne 2026), Cégep Marie-Victorin
**Équipe :** Akli Tamani, Alphousseiny Konaté
**Plateforme :** Arduino Nano ESP32 (ABX00083), MicroPython

## Description

Coffre qui s'ouvre avec un code à 4 chiffres entré à l'encodeur rotatif. Il comprend :

- un encodeur rotatif (molette : saisie du code, réveil du coffre, verrouillage) ;
- un détecteur de mouvement PIR placé **dans** le coffre (détection d'effraction) ;
- un servomoteur SG90 (loquet) ;
- un écran OLED SSD1306 (composant nouveau) ;
- une matrice DEL 8x8 (icônes d'état) ;
- une DEL RGB (rouge = verrouillé, vert = ouvert) ;
- un buzzer actif (bips et alarme) ;
- une alarme et un blocage après 3 échecs.

## Livrables

- [Livrable 1 : Plan de projet](docs/L1-SafeBox-Plan-de-projet.docx) (version remise le 25 novembre)
- [Livrable 1, version 2 : plan mis à jour](docs/L1-SafeBox-Plan-de-projet-v2.docx) (2 décembre : changements, scénarios, itérations)
- Livrable 2 : tests séparés des composants dans [`src/tests/`](src/tests/)

| Test | Composant | Responsable |
|---|---|---|
| `test_oled.py` | Écran OLED SSD1306 (composant nouveau) | Akli |
| `test_servo.py` | Servomoteur SG90 | Akli |
| `test_buzzer.py` | Buzzer actif | Akli |
| `test_ldr.py` | Photorésistance (retirée du projet final, voir « Changements ») | Alphousseiny |
| `test_pir.py` | Détecteur de mouvement PIR | Alphousseiny |
| `test_matrix.py` | Matrice DEL 8x8 | Alphousseiny |
| `test_encoder.py` | Encodeur rotatif (molette) | Akli |

## Scénarios du MVP

Code secret par défaut : **1 2 3 4** (défini dans `config.py`). Un code changé est sauvegardé dans `code.txt` sur la carte et survit à un redémarrage.

États du coffre : `FERMÉ`, `SAISIE`, `OUVERT`, `BLOQUÉ`, `ALARME`, `ADMIN`.

| Priorité | Scénario | Pourquoi |
|---|---|---|
| 1 | Ouverture du coffre | Fonction principale ; utilise presque tous les composants |
| 2 | Mauvais code et blocage | Cas limite exigé par l'énoncé |
| 3 | Effraction | Seule raison d'être du PIR (capteur numérique) |
| 4 | Changer le mot de passe | Fonction de produit ; réutilise la saisie du scénario 1 |

### Scénario 1 : ouverture du coffre (happy path) – priorité 1

| # | État | Action de l'utilisateur | Réaction du coffre |
|---|---|---|---|
| 1 | FERMÉ | Aucune | OLED, matrice et DEL éteints · servo à 0° (verrouillé) |
| 2 | FERMÉ → SAISIE | Tourne la molette | OLED : `Code: _ _ _ _` · matrice : cadenas fermé · DEL rouge |
| 3 | SAISIE | Entre **1**, **2**, **3** (tourner + appui court) | Bip court à chaque chiffre · OLED : `Code: * * * _` |
| 4 | SAISIE | Entre **4** | Vérification du code |
| 5 | SAISIE → OUVERT | Aucune | 2 bips · servo à 90° · matrice : cadenas ouvert · DEL verte · OLED : `Ouvert` |
| 6 | OUVERT | Ouvre la porte, prend ses objets | Le PIR détecte la main : le coffre reste ouvert |
| 7 | OUVERT → FERMÉ | Referme la porte, puis appui long | Servo à 0° · cadenas fermé · DEL rouge · OLED : `Verrouillé` |

**Résultat attendu :** le coffre s'ouvre seulement avec le bon code et se reverrouille à la demande.

### Scénario 2 : mauvais code (cas limite) – priorité 2

Code entré : **0 0 0 0**, trois fois.

| # | État | Action de l'utilisateur | Réaction du coffre |
|---|---|---|---|
| 1 | FERMÉ | Aucune | Tout éteint · servo à 0° |
| 2 | FERMÉ → SAISIE | Tourne la molette | OLED : `Code: _ _ _ _` · cadenas fermé · DEL rouge |
| 3 | SAISIE | Entre **0 0 0 0** | Bip long · matrice : ✖ · OLED : `Code refusé – 2 essais` |
| 4 | SAISIE | Entre **0 0 0 0** (2ᵉ fois) | Bip long · OLED : `Code refusé – 1 essai` |
| 5 | SAISIE → BLOQUÉ | Entre **0 0 0 0** (3ᵉ fois) | 3 bips · DEL rouge clignotante · OLED : `Bloqué 30 s` |
| 6 | BLOQUÉ | Tourne la molette | Ignoré |
| 7 | BLOQUÉ → SAISIE | Attend 30 s | OLED : `Code: _ _ _ _` · 3 essais rétablis |

**Résultat attendu :** le servo reste à 0° pendant toute la séquence ; après 3 échecs, la saisie est bloquée 30 s.

### Scénario 3 : effraction – priorité 3

| # | État | Action de l'utilisateur | Réaction du coffre |
|---|---|---|---|
| 1 | FERMÉ | Coffre verrouillé, aucune action | Tout éteint · servo à 0° |
| 2 | FERMÉ → ALARME | Force la porte et passe la main dedans | Le PIR détecte un mouvement : buzzer continu · DEL rouge clignotante · OLED : `EFFRACTION !` |
| 3 | ALARME | Tourne la molette | OLED : `Code: _ _ _ _` (l'alarme continue) |
| 4 | ALARME → FERMÉ | Entre le bon code | Alarme arrêtée · OLED : `Alarme désactivée` · le coffre reste verrouillé |

**Résultat attendu :** tout mouvement dans un coffre verrouillé déclenche l'alarme, que seul le bon code arrête.

### Scénario 4 : changer le mot de passe – priorité 4

Code actuel : **1 2 3 4** · nouveau code : **4 7 2 9**.

| # | État | Action de l'utilisateur | Réaction du coffre |
|---|---|---|---|
| 1 | FERMÉ → OUVERT | Entre le code actuel (1 2 3 4) | Le coffre s'ouvre (scénario 1) |
| 2 | OUVERT → ADMIN | Appui long de 3 s sur la molette | 1 bip · DEL jaune · OLED : `Nouveau code: _ _ _ _` |
| 3 | ADMIN | Entre **4 7 2 9** | OLED : `Confirmer: _ _ _ _` |
| 4 | ADMIN | Entre **4 7 2 9** à nouveau | 2 bips · OLED : `Code changé` · code sauvegardé dans `code.txt` |
| 5 | ADMIN → OUVERT | Aucune | Retour à l'état ouvert ; un appui long reverrouille |
| 4b | ADMIN → OUVERT | Confirmation différente (ex. 4 7 2 8) | Bip long · OLED : `Codes différents` · l'ancien code est gardé |

**Résultat attendu :** le nouveau code ouvre le coffre, l'ancien ne fonctionne plus, et le changement survit à un redémarrage.

### Composants utilisés par scénario

| Composant | Scénario 1 | Scénario 2 | Scénario 3 | Scénario 4 |
|---|---|---|---|---|
| Encodeur rotatif | ✔ | ✔ | ✔ | ✔ |
| OLED (composant nouveau) | ✔ | ✔ | ✔ | ✔ |
| Matrice 8x8 | ✔ | ✔ | | ✔ |
| DEL RGB | ✔ | ✔ | ✔ | ✔ |
| Buzzer | ✔ | ✔ | ✔ | ✔ |
| Servo SG90 | ✔ | | | ✔ |
| PIR (dans le coffre) | ✔ | | ✔ | |

### Hors MVP (si le temps le permet)

- Reverrouillage automatique après 10 s sans mouvement dans le coffre
- Saisie abandonnée : retour à l'état FERMÉ après 10 s sans action
- Délai de stabilisation du PIR au démarrage

## Plan de travail (progression itérative)

Chaque itération ajoute une fonction qui marche de bout en bout. L'équipe ne pouvant pas se voir avant le 9 décembre, chacun teste ses modules sur sa carte et les pousse sur GitHub ; l'intégration se fait sur le montage complet. Une itération est terminée quand le code est testé sur la carte, poussé, et noté dans le journal des contributions.

| Itération | Date | Résultat visible |
|---|---|---|
| 1 | jeu. 3 déc. | Scénario 1 en console : le code 1234 entré à la molette affiche « OUVERT » |
| 2 | ven. 4 déc. | Scénario 1 complet : servo, OLED, DEL, buzzer et matrice suivent l'état |
| 3 | sam. 5 déc. | Scénario 2 : blocage après 3 mauvais codes |
| 4 | dim. 6 déc. | Scénario 3 : alarme en cas d'effraction |
| 5 | lun. 7 déc. | Scénarios 1 à 3 enchaînés · boîte et essai du loquet |
| 6 | mar. 8 déc. | Premier test complet filmé |
| **L3** | **mer. 9 déc.** | **Démo des scénarios 1 à 3** |
| 7 | après le L3 | Scénario 4 : changer le mot de passe |
| 8 | après le L3 | Intégration dans la maquette |

## Matériel

| Composant | Rôle | Source |
|---|---|---|
| Arduino Nano ESP32 (ABX00083) | Microcontrôleur | Kit personnel |
| Écran OLED 0,91" 128x32 (SSD1306, I2C 0x3C) | Affichage principal — **composant nouveau** | Armoire |
| Matrice DEL 8x8 (HT16K33, I2C 0x70) | Icônes d'état | Armoire |
| Détecteur de mouvement PIR (Keyestudio) | Capteur numérique : mouvement dans le coffre (effraction) | Armoire |
| Encodeur rotatif KY-040 avec bouton | Saisie du code, réveil, verrouillage | Armoire |
| Servomoteur SG90 | Loquet (PWM 50 Hz) | Armoire |
| Buzzer actif (Keyestudio) | Bips et alarme | Armoire |
| DEL RGB (anode commune) | État visuel | Kit personnel |

Pilote externe : `src/lib/ssd1306.py` (pilote officiel de micropython-lib).

## Branchements

| Composant | Signal | Broche ESP32 | Alimentation |
|---|---|---|---|
| OLED | SDA / SCL | A4 / A5 | 3V3 |
| Matrice 8x8 | SDA / SCL | A4 / A5 (bus partagé avec l'OLED) | comme à l'E2 |
| PIR | S (OUT) | A2 | VBUS (5 V) |
| Servo SG90 | orange (signal) | D5 | VBUS (5 V), fil rouge |
| Buzzer actif | S | D6 | 3V3 |
| DEL RGB | R / G | D7 / D8 | broche commune sur 3V3 |
| Encodeur rotatif | CLK / DT / SW | D2 / D3 / D4 | 3V3 |

Toutes les masses sont communes (GND). Seuls le servo et le PIR sont sur VBUS ; l'OLED ne doit jamais être branché sur VBUS.

## Changements depuis le plan (L1)

- **Photorésistance retirée.** Le PIR est déplacé à l'intérieur du coffre : il détecte une main quand le coffre est verrouillé (effraction) et sert au reverrouillage automatique.
- **Encodeur rotatif** : compté comme capteur analogique, avec l'accord de l'enseignant (2 décembre 2026). Il réveille aussi le coffre (rôle tenu avant par le PIR).
- **Composant nouveau : écran OLED SSD1306** (la matrice 8x8 avait déjà été vue en classe).
- **Code par défaut : 1 2 3 4**, modifiable par l'utilisateur (scénario 4) et sauvegardé dans `code.txt`.
- **État VEILLE renommé FERMÉ** : c'est l'état de base du coffre verrouillé.

## Installation

_À compléter._

## Utilisation

_À compléter._

## Limites connues

_À compléter._

## Utilisation de l'IA

_À compléter._
