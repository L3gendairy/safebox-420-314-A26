# test_i2c.py -- Diagnostic : cherche l'OLED (0x3C) et la matrice (0x70) sur les deux bus possibles
from machine import Pin, I2C
import time

BUS = [
    ("bus 0 : SDA=A4, SCL=A5", 0, "A4", "A5"),
    ("bus 1 : SDA=A6, SCL=A7", 1, "A6", "A7"),
    ("bus 0 inversé : SDA=A5, SCL=A4", 0, "A5", "A4"),
    ("bus 1 inversé : SDA=A7, SCL=A6", 1, "A7", "A6"),
]

trouve = None
for nom, num, sda, scl in BUS:
    try:
        i2c = I2C(num, sda=Pin(getattr(Pin.board, sda)), scl=Pin(getattr(Pin.board, scl)), freq=100_000)
        adresses = i2c.scan()
        print(nom, "->", [hex(a) for a in adresses])
        if 0x3C in adresses and trouve is None:
            trouve = (nom, i2c)
    except Exception as e:
        print(nom, "-> erreur :", e)

if trouve is None:
    print("\nOLED introuvable sur tous les bus : vérifiez que SDA et SCK sont bien enfoncés")
    print("et branchés sur A4/A5 (ou A6/A7). VCC -> 3V3, GND -> GND.")
else:
    nom, i2c = trouve
    print("\nOLED trouvé sur", nom)
    if "inversé" in nom:
        print("=> SDA et SCK sont inversés : échangez les deux fils.")
    from ssd1306 import SSD1306_I2C
    ecran = SSD1306_I2C(128, 32, i2c, addr=0x3C)
    ecran.fill(0)
    ecran.text("OLED OK", 0, 0)
    ecran.text(nom[:16], 0, 16)
    ecran.show()
    print("L'écran doit afficher 'OLED OK'")
