# matrix.py -- Matrice DEL 8x8 (HT16K33, I2C 0x70) : icônes d'état
import config

CADENAS_FERME = [0b00111100, 0b01000010, 0b01000010, 0b11111111,
                 0b11100111, 0b11100111, 0b11111111, 0b11111111]
CADENAS_OUVERT = [0b00111100, 0b00000010, 0b00000010, 0b11111111,
                  0b11100111, 0b11100111, 0b11111111, 0b11111111]
CROIX = [0b10000001, 0b01000010, 0b00100100, 0b00011000,
         0b00011000, 0b00100100, 0b01000010, 0b10000001]
ALERTE = [0b00011000, 0b00011000, 0b00011000, 0b00011000,
          0b00011000, 0b00000000, 0b00011000, 0b00011000]
VIDE = [0] * 8


class Matrix:
    """Icônes sur la matrice 8x8. Si elle est absente, le coffre continue sans elle."""

    def __init__(self, i2c):
        self.i2c = i2c
        self.ok = False
        try:
            if config.ADRESSE_MATRICE in i2c.scan():
                for commande in (0x21, 0x81, 0xE4):   # oscillateur, affichage, luminosité
                    i2c.writeto(config.ADRESSE_MATRICE, bytes([commande]))
                self.ok = True
            else:
                print("Matrice introuvable : le coffre continue sans elle")
        except OSError as e:
            print("Erreur matrice :", e)

    def afficher(self, dessin):
        if not self.ok:
            return
        try:
            for rangee, octet in enumerate(dessin):
                if config.MATRICE_INVERSER_RANGEES:
                    rangee = 7 - rangee
                self.i2c.writeto(config.ADRESSE_MATRICE, bytes([rangee * 2, octet]))
        except OSError as e:
            print("Matrice décrochée :", e)
            self.ok = False

    def effacer(self):
        self.afficher(VIDE)
