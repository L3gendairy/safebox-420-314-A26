# Test de l'écran OLED 0,91" 128x32 (SSD1306, I2C) : SDA = A6, SCL = A7 (bus I2C 1)
# Ctrl+C : efface l'écran, l'éteint et termine le test
from machine import Pin, I2C
import time

from ssd1306 import SSD1306_I2C  # pilote dans lib/

ADRESSE_OLED = 0x3C
FREQ_I2C = 100_000  # 100 kHz : plus fiable avec des fils Dupont que 400 kHz

# Bus I2C 1, séparé de la matrice (qui reste sur le bus 0, A4/A5)
i2c = I2C(1, sda=Pin(Pin.board.A6), scl=Pin(Pin.board.A7), freq=FREQ_I2C)


def connecter_oled():
    """Cherche l'OLED sur le bus I2C et l'initialise. Retourne l'écran ou None."""
    adresses = i2c.scan()
    print("Adresses I2C détectées :", [hex(a) for a in adresses])
    if ADRESSE_OLED not in adresses:
        print("OLED introuvable à 0x3C : vérifiez SDA (A6), SCL (A7), 3.3 V et GND.")
        return None
    try:
        return SSD1306_I2C(128, 32, i2c, addr=ADRESSE_OLED)
    except OSError as e:
        print("Échec de l'initialisation de l'OLED :", e)
        return None


def eteindre(ecran):
    """Efface et éteint l'écran, sans planter s'il est débranché."""
    if ecran is None:
        return
    try:
        ecran.fill(0)
        ecran.show()
        ecran.poweroff()
    except OSError:
        pass


ecran = connecter_oled()
compteur = 0
erreurs = 0
print("Affichage en cours (Ctrl+C pour arrêter)")

try:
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
except KeyboardInterrupt:
    print("\nArrêt demandé (Ctrl+C)")
finally:
    eteindre(ecran)  # exécuté dans tous les cas
    print("Fin du test, écran éteint")