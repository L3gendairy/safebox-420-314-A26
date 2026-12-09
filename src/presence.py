# presence.py -- Détecteur de mouvement PIR, placé dans le coffre
from machine import Pin
import time
import config


class Presence:
    def __init__(self):
        # PULL_DOWN : si le PIR est débranché, on lit 0 (pas de fausse alarme)
        self.pir = Pin(getattr(Pin.board, config.BROCHE_PIR), Pin.IN, Pin.PULL_DOWN)
        self.depart = time.ticks_ms()

    def pret(self):
        """Faux pendant la stabilisation du PIR après la mise sous tension."""
        return time.ticks_diff(time.ticks_ms(), self.depart) >= config.PIR_STABILISATION_S * 1000

    def mouvement(self):
        return self.pret() and self.pir.value() == 1

    def secondes_restantes(self):
        reste = config.PIR_STABILISATION_S * 1000 - time.ticks_diff(time.ticks_ms(), self.depart)
        return max(0, reste // 1000)
