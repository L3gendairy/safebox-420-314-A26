# config.py -- Réglages de SafeBox (broches, délais, code par défaut)

# Encodeur rotatif KY-040 (la molette)
BROCHE_CLK = "D2"
BROCHE_DT = "D3"
BROCHE_SW = "D4"

# Code secret par défaut (4 chiffres)
CODE_DEFAUT = "1234"
LONGUEUR_CODE = 4

# Bouton de la molette
ANTI_REBOND_MS = 30      # ignore les rebonds mécaniques
APPUI_LONG_MS = 1000     # au-delà : appui long

# Matrice DEL 8x8 (HT16K33, I2C bus 0)
BROCHE_MATRICE_SDA = "A4"
BROCHE_MATRICE_SCL = "A5"
ADRESSE_MATRICE = 0x70
INVERSER_RANGEES = True   # mettre False si l'icône apparaît à l'envers