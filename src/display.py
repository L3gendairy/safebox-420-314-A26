# display.py -- Écran OLED 0,91" 128x32 (SSD1306) : 4 lignes de 16 caractères
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import time
import config


class Display:
    """Affichage sur l'OLED. Si l'écran est absent ou décroche, le coffre continue sans lui."""

    def __init__(self, i2c):
        self.i2c = i2c
        self.ecran = None
        self.derniere_tentative = 0
        self.lignes = None          # dernier texte affiché (évite de redessiner pour rien)
        self.connecter()

    def connecter(self):
        """Cherche l'OLED sur le bus principal (A4/A5), sinon sur le bus 2 (A6/A7)."""
        try:
            if config.ADRESSE_OLED not in self.i2c.scan():
                bus2 = I2C(1, sda=Pin(getattr(Pin.board, config.BROCHE_SDA_OLED)),
                           scl=Pin(getattr(Pin.board, config.BROCHE_SCL_OLED)), freq=config.FREQ_I2C)
                print("Bus OLED (A6/A7) :", [hex(a) for a in bus2.scan()])
                if config.ADRESSE_OLED in bus2.scan():
                    self.i2c = bus2
            if config.ADRESSE_OLED in self.i2c.scan():
                self.ecran = SSD1306_I2C(128, 32, self.i2c, addr=config.ADRESSE_OLED)
                print("OLED trouvé")
            else:
                print("OLED introuvable (ni A4/A5, ni A6/A7) : le coffre continue sans écran")
        except OSError as e:
            print("Erreur OLED :", e)
            self.ecran = None

    def afficher(self, ligne1="", ligne2="", ligne3="", ligne4=""):
        lignes = (ligne1, ligne2, ligne3, ligne4)
        if self.ecran is None:
            # Écran perdu : nouvelle tentative de connexion toutes les 2 s
            if time.ticks_diff(time.ticks_ms(), self.derniere_tentative) < 2000:
                return
            self.derniere_tentative = time.ticks_ms()
            self.connecter()
            if self.ecran is None:
                return
            self.lignes = None
        if lignes == self.lignes:
            return
        try:
            self.ecran.fill(0)
            for i, texte in enumerate((ligne1, ligne2, ligne3, ligne4)):
                self.ecran.text(texte[:16], 0, i * 8)
            self.ecran.show()
            self.lignes = lignes
        except OSError as e:
            print("OLED décroché :", e)
            self.ecran = None

    def eteindre(self):
        self.afficher()
