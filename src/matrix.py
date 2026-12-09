# matrix.py -- Matrice DEL 8x8 (HT16K33, I2C) : icônes d'état
from machine import Pin, I2C

import config

CADENAS_FERME = [
    0b00111100,
    0b01000010,
    0b01000010,
    0b11111111,
    0b11100111,
    0b11100111,
    0b11111111,
    0b11111111,
]
CADENAS_OUVERT = [
    0b00111100,
    0b00000010,
    0b00000010,
    0b11111111,
    0b11100111,
    0b11100111,
    0b11111111,
    0b11111111,
]
CROIX = [
    0b11000011,
    0b11100111,
    0b01111110,
    0b00111100,
    0b00111100,
    0b01111110,
    0b11100111,
    0b11000011,
]

ICONES = {
    "ferme": CADENAS_FERME,
    "ouvert": CADENAS_OUVERT,
    "croix": CROIX,
}


class Matrix:
    """Affiche des icônes sur la matrice. Si elle est absente, ne fait rien."""

    def __init__(self):
        self.disponible = False
        self.i2c = I2C(0,
                       sda=Pin(getattr(Pin.board, config.BROCHE_MATRICE_SDA)),
                       scl=Pin(getattr(Pin.board, config.BROCHE_MATRICE_SCL)),
                       freq=100_000)
        if config.ADRESSE_MATRICE in self.i2c.scan():
            try:
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([0x21]))  # oscillateur
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([0x81]))  # affichage allumé
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([0xE4]))  # luminosité moyenne
                self.disponible = True
            except OSError:
                pass
        if not self.disponible:
            print("Matrice absente : le système continue sans elle")

    def afficher(self, nom):
        """Affiche l'icône 'ferme', 'ouvert' ou 'croix'. Sans effet si la matrice est absente."""
        if not self.disponible:
            return
        dessin = ICONES.get(nom)
        if dessin is None:
            return
        try:
            for rangee, octet in enumerate(dessin):
                if config.INVERSER_RANGEES:
                    rangee = 7 - rangee
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([rangee * 2, octet]))
        except OSError:
            self.disponible = False   # débranchée en marche : on arrête d'écrire

    def effacer(self):
        if not self.disponible:
            return
        try:
            for rangee in range(8):
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([rangee * 2, 0]))
        except OSError:
            self.disponible = False