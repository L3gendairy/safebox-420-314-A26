# Test simple de la molette (encodeur KY-040) : CLK = D2, DT = D3, SW = D4
from machine import Pin
import time

clk = Pin(Pin.board.D2, Pin.IN, Pin.PULL_UP)
dt = Pin(Pin.board.D3, Pin.IN, Pin.PULL_UP)
bouton = Pin(Pin.board.D4, Pin.IN, Pin.PULL_UP)

compteur = 0
dernier_clk = clk.value()

print("Tourne la molette ou appuie dessus (Ctrl+C pour arrêter)")

try:
    while True:
        etat_clk = clk.value()
        if etat_clk != dernier_clk and etat_clk == 0:   # un cran
            if dt.value() == 1:
                compteur += 1
            else:
                compteur -= 1
            print("Compteur :", compteur)
        dernier_clk = etat_clk

        if bouton.value() == 0:                          # 0 = appuyé
            print("Bouton appuyé")
            time.sleep_ms(300)                           # évite de répéter le message

        time.sleep_ms(1)
except KeyboardInterrupt:
    print("Fin du test")