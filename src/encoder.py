# encoder.py -- Molette (encodeur rotatif KY-040) : rotation, appui court, appui long
from machine import Pin
import time

import config

# Événements renvoyés par Molette.lire()
TOURNE_DROITE = "droite"
TOURNE_GAUCHE = "gauche"
APPUI_COURT = "appui_court"
APPUI_LONG = "appui_long"


class Molette:
    """Lit la molette sans bloquer. Appeler lire() à chaque tour de la boucle principale."""

    def __init__(self):
        self.clk = Pin(getattr(Pin.board, config.BROCHE_CLK), Pin.IN, Pin.PULL_UP)
        self.dt = Pin(getattr(Pin.board, config.BROCHE_DT), Pin.IN, Pin.PULL_UP)
        self.bouton = Pin(getattr(Pin.board, config.BROCHE_SW), Pin.IN, Pin.PULL_UP)
        self.dernier_clk = self.clk.value()
        self.etat_bouton = 1            # 1 = relâché, 0 = enfoncé
        self.dernier_changement = 0
        self.debut_appui = 0

    def lire(self):
        """Retourne un événement (TOURNE_DROITE, TOURNE_GAUCHE, APPUI_COURT, APPUI_LONG) ou None."""
        # Rotation : un cran = un front descendant sur CLK
        etat_clk = self.clk.value()
        evenement = None
        if etat_clk != self.dernier_clk and etat_clk == 0:
            if self.dt.value() != etat_clk:
                evenement = TOURNE_DROITE
            else:
                evenement = TOURNE_GAUCHE
        self.dernier_clk = etat_clk
        if evenement:
            return evenement

        # Bouton : anti-rebond, puis durée de l'appui au relâchement
        lecture = self.bouton.value()
        maintenant = time.ticks_ms()
        if (lecture != self.etat_bouton
                and time.ticks_diff(maintenant, self.dernier_changement) > config.ANTI_REBOND_MS):
            self.dernier_changement = maintenant
            self.etat_bouton = lecture
            if lecture == 0:                    # enfoncé
                self.debut_appui = maintenant
            else:                               # relâché
                duree = time.ticks_diff(maintenant, self.debut_appui)
                return APPUI_LONG if duree >= config.APPUI_LONG_MS else APPUI_COURT
        return None