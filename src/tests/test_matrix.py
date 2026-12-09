# Test de la matrice DEL 8x8 (HT16K33, I2C à 0x70) : SDA = A4, SCL = A5
# Commandes au clavier : 1 = cadenas fermé, 2 = cadenas ouvert, 0 = éteindre, q = quitter
# Ctrl+C : éteint la matrice et termine le test
from machine import Pin, I2C

ADRESSE_MATRICE = 0x70
INVERSER_RANGEES = True  # mettre False si le cadenas apparaît à l'envers

i2c = I2C(0, sda=Pin(Pin.board.A6), scl=Pin(Pin.board.A7), freq=100_000)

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


def initialiser():
    i2c.writeto(ADRESSE_MATRICE, bytes([0x21]))  # activer l'oscillateur interne
    i2c.writeto(ADRESSE_MATRICE, bytes([0x81]))  # allumer l'affichage, sans clignotement
    i2c.writeto(ADRESSE_MATRICE, bytes([0xE4]))  # luminosité moyenne


def afficher(dessin):
    """Envoie les 8 lignes du dessin (une ligne tous les 2 registres)."""
    for rangee, octet in enumerate(dessin):
        if INVERSER_RANGEES:
            rangee = 7 - rangee
        i2c.writeto(ADRESSE_MATRICE, bytes([rangee * 2, octet]))


def effacer():
    afficher([0] * 8)


def eteindre():
    """Efface la matrice et coupe l'affichage, sans planter si elle est débranchée."""
    try:
        effacer()
        i2c.writeto(ADRESSE_MATRICE, bytes([0x80]))  # affichage éteint
    except OSError:
        pass


adresses = i2c.scan()
print("Adresses I2C détectées :", [hex(a) for a in adresses])

if ADRESSE_MATRICE not in adresses:
    print("Matrice introuvable à 0x70 : vérifiez SDA (A4), SCL (A5), VCC et GND.")
else:
    initialiser()
    effacer()
    print("1 = fermé | 2 = ouvert | 0 = éteindre | q = quitter | Ctrl+C = arrêter")
    try:
        while True:
            choix = input("> ").strip().lower()
            if choix == "1":
                afficher(CADENAS_FERME)
                print("Cadenas fermé")
            elif choix == "2":
                afficher(CADENAS_OUVERT)
                print("Cadenas ouvert")
            elif choix == "0":
                effacer()
                print("Matrice éteinte")
            elif choix == "q":
                break
            else:
                print("Commande inconnue : tape 1, 2, 0 ou q")
    except KeyboardInterrupt:
        print("\nArrêt demandé (Ctrl+C)")
    except OSError as e:
        print("Communication perdue avec la matrice :", e)
    finally:
        eteindre()  # exécuté dans tous les cas : q, Ctrl+C ou erreur
        print("Fin du test, matrice éteinte")