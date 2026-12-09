# presence.py -- Détecteur de mouvement PIR (dans le coffre)
from machine import Pin
import time

import config


class Presence:
    """Lit le PIR sans bloquer. Appeler update() à chaque tour de la boucle principale."""

    def __init__(self):
        self.pir = Pin(getattr(Pin.board, config.BROCHE_PIR), Pin.IN)
        self.debut = time.ticks_ms()
        self.dernier_mouvement = self.debut
        self.mouvement_detecte = False

    def stabilise(self):
        """True quand le délai de stabilisation au démarrage est écoulé."""
        ecoule = time.ticks_diff(time.ticks_ms(), self.debut)
        return ecoule >= config.STABILISATION_PIR_MS

    def update(self):
        """Lit le PIR. Pendant la stabilisation, les lectures sont ignorées."""
        if not self.stabilise():
            self.mouvement_detecte = False
            return
        self.mouvement_detecte = self.pir.value() == 1
        if self.mouvement_detecte:
            self.dernier_mouvement = time.ticks_ms()

    def mouvement(self):
        """True si un mouvement est détecté (toujours False pendant la stabilisation)."""
        return self.mouvement_detecte

    def inactif(self):
        """True si aucun mouvement depuis INACTIVITE_MS."""
        pause = time.ticks_diff(time.ticks_ms(), self.dernier_mouvement)
        return pause >= config.INACTIVITE_MS