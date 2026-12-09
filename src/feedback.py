# feedback.py -- Buzzer actif : bips et alarme, sans bloquer la boucle
from machine import Pin
import time
import config


class Feedback:
    def __init__(self):
        self.buzzer = Pin(getattr(Pin.board, config.BROCHE_BUZZER), Pin.OUT, value=0)
        self.bips = []            # liste de (début_ms, fin_ms) des bips programmés
        self.alarme = False       # sonnerie intermittente

    def bip(self, nombre=1, duree_ms=100, pause_ms=100):
        """Programme des bips sans bloquer la boucle."""
        t = time.ticks_ms()
        for i in range(nombre):
            debut = time.ticks_add(t, i * (duree_ms + pause_ms))
            self.bips.append((debut, time.ticks_add(debut, duree_ms)))

    def demarrer_alarme(self):
        self.alarme = True

    def arreter_alarme(self):
        self.alarme = False
        self.buzzer.value(0)

    def eteindre(self):
        self.arreter_alarme()
        self.bips = []

    def mettre_a_jour(self):
        """À appeler à chaque tour de boucle : fait avancer les bips et l'alarme."""
        t = time.ticks_ms()
        son = False
        if self.alarme:
            son = (t // 250) % 2 == 0               # 250 ms on / 250 ms off
        self.bips = [b for b in self.bips if time.ticks_diff(b[1], t) > 0]
        for debut, fin in self.bips:
            if time.ticks_diff(t, debut) >= 0:
                son = True
        self.buzzer.value(1 if son else 0)
