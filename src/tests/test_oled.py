# Test de l'écran OLED 0,91" 128x32 (SSD1306, I2C) : SDA = A4, SCL = A5
from machine import Pin, I2C
import time

from ssd1306 import SSD1306_I2C  # pilote dans lib/

ADRESSE_OLED = 0x3C

i2c = I2C(0, sda=Pin(Pin.board.A4), scl=Pin(Pin.board.A5), freq=400_000)

peripheriques = i2c.scan()
print("Adresses I2C détectées :", [hex(a) for a in peripheriques])

if ADRESSE_OLED not in peripheriques:
    print("OLED introuvable à l'adresse 0x3C.")
    print("Vérifiez SDA (A4), SCL (A5), l'alimentation 3.3 V et la masse.")
else:
    ecran = SSD1306_I2C(128, 32, i2c, addr=ADRESSE_OLED)
    compteur = 0
    print("Affichage en cours (Ctrl+C pour arrêter)")
    while True:
        ecran.fill(0)                                  # effacer le tampon
        ecran.text("SafeBox", 0, 0)
        ecran.text("Compteur: " + str(compteur), 0, 16)
        ecran.show()                                   # envoyer le tampon à l'écran
        compteur += 1
        time.sleep(1)
