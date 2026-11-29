# Test de l'écran OLED 0,91" 128x32 (SSD1306, I2C) : SDA = A4, SCL = A5
from machine import Pin, I2C
import time

from ssd1306 import SSD1306_I2C  # pilote dans lib/

ADRESSE_OLED = 0x3C
FREQ_I2C = 100_000  # 100 kHz : plus fiable avec des fils Dupont que 400 kHz

i2c = I2C(0, sda=Pin(Pin.board.A4), scl=Pin(Pin.board.A5), freq=FREQ_I2C)


def connecter_oled():
    """Cherche l'OLED sur le bus I2C et l'initialise. Retourne l'écran ou None."""
    adresses = i2c.scan()
    print("Adresses I2C détectées :", [hex(a) for a in adresses])
    if ADRESSE_OLED not in adresses:
        print("OLED introuvable à 0x3C : vérifiez SDA (A4), SCL (A5), 3.3 V et GND.")
        return None
    try:
        return SSD1306_I2C(128, 32, i2c, addr=ADRESSE_OLED)
    except OSError as e:
        print("Échec de l'initialisation de l'OLED :", e)
        return None


ecran = connecter_oled()
compteur = 0
erreurs = 0
print("Affichage en cours (Ctrl+C pour arrêter)")

while True:
    if ecran is None:
        time.sleep(2)
        ecran = connecter_oled()  # nouvelle tentative
        continue
    try:
        ecran.fill(0)                                  # effacer le tampon
        ecran.text("SafeBox", 0, 0)
        ecran.text("Compteur: " + str(compteur), 0, 16)
        ecran.show()                                   # envoyer le tampon à l'écran
        compteur += 1
    except OSError as e:
        erreurs += 1
        print("Communication perdue avec l'OLED (" + str(e) + "), erreurs :", erreurs)
        ecran = None  # on retentera la connexion
    time.sleep(1)