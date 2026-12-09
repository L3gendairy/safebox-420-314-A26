# config.py -- Réglages de SafeBox (broches, délais, code par défaut)

# --- Code secret ---
CODE_DEFAUT = "1234"
LONGUEUR_CODE = 4
ESSAIS_MAX = 3

# --- Encodeur rotatif KY-040 (la molette) ---
BROCHE_CLK = "D2"
BROCHE_DT = "D3"
BROCHE_SW = "D4"
ANTI_REBOND_MS = 30
APPUI_LONG_MS = 1000

# --- Bus I2C (OLED 0x3C + matrice 0x70 sur les mêmes fils) ---
BROCHE_SDA = "A4"
BROCHE_SCL = "A5"
FREQ_I2C = 100_000
ADRESSE_OLED = 0x3C
ADRESSE_MATRICE = 0x70
BROCHE_SDA_OLED = "A6"           # 2e bus possible pour l'OLED
BROCHE_SCL_OLED = "A7"
MATRICE_INVERSER_RANGEES = True   # False si les icônes sont à l'envers

# --- Sorties ---
BROCHE_SERVO = "D5"
BROCHE_BUZZER = "D6"
ANGLE_VERROUILLE = 0
ANGLE_OUVERT = 90

# --- PIR (dans le coffre) ---
BROCHE_PIR = "A2"
PIR_STABILISATION_S = 30          # le PIR donne des lectures fausses au démarrage

# --- Délais ---
BLOCAGE_S = 30                    # durée du blocage après 3 échecs
MESSAGE_MS = 2000                 # durée des messages temporaires ("Code refusé"...)
