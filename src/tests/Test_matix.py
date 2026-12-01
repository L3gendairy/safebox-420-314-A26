# Test de la matrice DEL 8x8 (HT16K33, I2C à 0x70) : SDA = A4, SCL = A5
from machine import Pin, I2C
import time

ADRESSE_MATRICE = 0x70

i2c = I2C(0, sda=Pin(Pin.board.A4), scl=Pin(Pin.board.A5), freq=100_000)

adresses = i2c.scan()
print("Adresses I2C détectées :", [hex(a) for a in adresses])

# Dessins 8x8 : une ligne par octet, bit à 1 = DEL allumée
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
    0b01000010,
    0b01000000,
    0b11111111,
    0b11100111,
    0b11100111,
    0b11111111,
    0b11111111,
]


def initialiser():
    i2c.writeto(ADRESSE_MATRICE, bytes([0x21]))  # activer l'oscillateur interne
    i2c.writeto(ADRESSE_MATRICE, bytes([0x81]))  # allumer l'affichage, sans clignotement
    i2c.writeto(ADRESSE_MATRICE, bytes([0xE4]))  # luminosité moyenne


def afficher(dessin):
    """Envoie les 8 lignes du dessin (une ligne tous les 2 registres)."""
    for rangee, octet in enumerate(dessin):
        i2c.writeto(ADRESSE_MATRICE, bytes([rangee * 2, octet]))


def effacer():
    afficher([0] * 8)


if ADRESSE_MATRICE not in adresses:
    print("Matrice introuvable à 0x70 : vérifiez SDA (A4), SCL (A5), VCC et GND.")
else:
    initialiser()
    print("Alternance cadenas fermé / ouvert (Ctrl+C pour arrêter)")
    try:
        while True:
            afficher(CADENAS_FERME)
            time.sleep(1)
            afficher(CADENAS_OUVERT)
            time.sleep(1)
    except KeyboardInterrupt:
        effacer()
        print("Matrice éteinte")
