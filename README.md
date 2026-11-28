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
- une matrice DEL 8x8 ;
- une alarme et un blocage après 3 échecs.

## Livrables

- [Livrable 1 : Plan de projet](docs/L1-SafeBox-Plan-de-projet.docx)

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

_À compléter._

## Branchements

_À compléter._

## Installation

_À compléter._

## Utilisation

_À compléter._

## Limites connues

_À compléter._

## Utilisation de l'IA

_À compléter._
