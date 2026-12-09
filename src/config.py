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

# Détecteur de mouvement PIR (dans le coffre)
BROCHE_PIR = "A2"
STABILISATION_PIR_MS = 30000   # lectures ignorées au démarrage (30 à 60 s)
INACTIVITE_MS = 10000          # sans mouvement pendant ce délai : coffre inactif

# Alarme
DELAI_APRES_ALARME_MS = 6000   # ignore le PIR après l'arrêt de l'alarme (sa sortie reste à 1 environ 5 s)