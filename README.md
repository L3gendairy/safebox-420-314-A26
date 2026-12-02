# SafeBox – Coffre sécurisé intelligent

**Cours :** 420-314 – Programmation de plateformes embarquées (Automne 2026), Cégep Marie-Victorin
**Équipe :** Akli Tamani, Alphousseiny Konaté
**Plateforme :** Arduino Nano ESP32 (ABX00083), MicroPython

## Description

Coffre qui s'ouvre avec un code à 4 chiffres entré à l'encodeur rotatif. Il comprend :

- un détecteur de mouvement PIR (présence devant le coffre) ;
- une photorésistance (détection d'ouverture) ;
- un servomoteur SG90 (loquet) ;
- un écran OLED SSD1306 (composant nouveau) ;
- une matrice DEL 8x8 (icônes d'état) ;
- une DEL RGB (rouge = verrouillé, vert = ouvert) ;
- un buzzer actif (bips et alarme) ;
- une alarme et un blocage après 3 échecs.

## Livrables

- [Livrable 1 : Plan de projet](docs/L1-SafeBox-Plan-de-projet.docx)
- Livrable 2 : tests séparés des composants dans [`src/tests/`](src/tests/)

| Test | Composant | Responsable |
|---|---|---|
| `test_oled.py` | Écran OLED SSD1306 (composant nouveau) | Akli |
| `test_servo.py` | Servomoteur SG90 | Akli |
| `test_buzzer.py` | Buzzer actif | Akli |
| `test_ldr.py` | Photorésistance | Alphousseiny |
| `test_pir.py` | Détecteur de mouvement PIR | Alphousseiny |
| `test_matrix.py` | Matrice DEL 8x8 | Alphousseiny |

## Organisation du code

Le code se travaille à deux niveaux. Les dossiers sont placés côte à côte sur le PC de chaque membre :

```
dossier de travail/
├── safebox-420-314-A26/        ce dépôt
│   └── src/                    machine commune
├── machine_Akli/               machine personnelle (hors du dépôt)
└── machine_Alphousseiny/       machine personnelle (hors du dépôt)
```

Chaque membre n'a besoin que de sa propre machine et du dépôt.

### Machine commune (`src/`)

Projet Pymakr « SafeBox » qui permet de téléverser tout le projet sur la carte. Il contient `boot.py`, `main.py`, `lib/` (pilotes externes) et `tests/` (scripts de test).

### Machines personnelles (`machine_<prénom>/`)

Projets Pymakr servant à développer et essayer son propre code. Chacun a la même structure que `src/`, plus un script `update.py`.

### Choisir un test

Dans `main.py`, écrire le nom du test dans la variable `TEST` (par exemple `TEST = "test_servo"`), puis téléverser le projet. La carte exécute `tests/<TEST>.py`.

### Publier avec `update.py`

`update.py` s'exécute sur le PC (pas sur la carte), depuis le dossier de sa machine :

```
python update.py "Message du commit"
```

Le script :

1. vérifie que `git config user.name` est défini ;
2. fait `git pull --rebase` dans le dépôt ;
3. copie `tests/test_*.py` vers `src/tests/` et `lib/*.py` vers `src/lib/` ;
4. affiche les fichiers modifiés (s'il n'y en a aucun, il s'arrête) ;
5. fait le commit (sans message : « Tests mis à jour par <prénom> ») puis `git push`.

Chacun publie ses propres fichiers depuis son propre compte. Les fichiers copiés remplacent ceux du même nom dans `src/` : il faut donc les modifier dans sa machine personnelle, pas directement dans `src/`. Le chemin du dépôt se change en haut de `update.py`.

## Matériel

| Composant | Rôle | Source |
|---|---|---|
| Arduino Nano ESP32 (ABX00083) | Microcontrôleur | Kit personnel |
| Écran OLED 0,91" 128x32 (SSD1306, I2C 0x3C) | Affichage principal — **composant nouveau** | Armoire |
| Matrice DEL 8x8 (HT16K33, I2C 0x70) | Icônes d'état | Armoire |
| Photorésistance (Keyestudio) | Capteur analogique : porte ouverte / fermée | Armoire |
| Détecteur de mouvement PIR (Keyestudio) | Capteur numérique : présence | Armoire |
| Encodeur rotatif avec bouton | Saisie du code | Armoire |
| Servomoteur SG90 | Loquet (PWM 50 Hz) | Armoire |
| Buzzer actif (Keyestudio) | Bips et alarme | Armoire |
| DEL RGB (anode commune) | État visuel | Kit personnel |

Pilote externe : `src/lib/ssd1306.py` (pilote officiel de micropython-lib).

## Branchements

| Composant | Signal | Broche ESP32 | Alimentation |
|---|---|---|---|
| OLED | SDA / SCL | A4 / A5 | 3V3 |
| Matrice 8x8 | SDA / SCL | A4 / A5 (bus partagé avec l'OLED) | comme à l'E2 |
| Photorésistance | S | A0 | 3V3 |
| PIR | S (OUT) | A2 | VBUS (5 V) |
| Servo SG90 | orange (signal) | D5 | VBUS (5 V), fil rouge |
| Buzzer actif | S | D6 | 3V3 |
| DEL RGB | R / G | D7 / D8 | broche commune sur 3V3 |
| Encodeur rotatif | CLK / DT / SW | D2 / D3 / D4 | 3V3 |

Toutes les masses sont communes (GND). Seuls le servo et le PIR sont sur VBUS ; l'OLED ne doit jamais être branché sur VBUS.

## Installation

_À compléter._

## Utilisation

_À compléter._

## Limites connues

_À compléter._

## Utilisation de l'IA

_À compléter._
