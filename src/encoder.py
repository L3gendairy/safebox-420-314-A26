# encoder.py -- Molette (encodeur rotatif KY-040) : rotation, appui court, appui long
# La rotation est lue par interruption : aucun cran n'est perdu, même pendant que l'OLED se met à jour.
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
        self.crans = 0                  # crans comptés par l'interruption (+ droite, - gauche)
        self.dernier_cran = 0
        self.etat_bouton = 1            # 1 = relâché, 0 = enfoncé
        self.dernier_changement = 0
        self.debut_appui = 0
        # Interruption sur le front descendant de CLK : un cran
        self.clk.irq(trigger=Pin.IRQ_FALLING, handler=self._cran)

    def _cran(self, broche):
        """Appelée automatiquement à chaque cran (interruption) : doit rester très courte."""
        maintenant = time.ticks_ms()
        if time.ticks_diff(maintenant, self.dernier_cran) < 3:   # anti-rebond du contact
            return
        self.dernier_cran = maintenant
        if self.dt.value() == 1:          # même règle que le test de la molette
            self.crans += 1
        else:
            self.crans -= 1

    def lire(self):
        """Retourne un événement (TOURNE_DROITE, TOURNE_GAUCHE, APPUI_COURT, APPUI_LONG) ou None."""
        # Rotation : on consomme un cran à la fois
        if self.crans > 0:
            self.crans -= 1
            return TOURNE_DROITE
        if self.crans < 0:
            self.crans += 1
            return TOURNE_GAUCHE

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
