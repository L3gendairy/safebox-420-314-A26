# Test du détecteur de mouvement PIR (module Keyestudio) sur A2 : entrée numérique
from machine import Pin
import time

pir = Pin(Pin.board.A2, Pin.IN)

print("Stabilisation du PIR (30 s environ)...")
time.sleep(30)  # le PIR donne des lectures fausses juste après la mise sous tension
print("Prêt. Passez la main devant le capteur (Ctrl+C pour arrêter)")

etat_precedent = None
while True:
    etat = pir.value()            # 1 = mouvement, 0 = rien
    if etat != etat_precedent:    # afficher seulement au changement d'état
        if etat:
            print("Mouvement détecté")
        else:
            print("Aucun mouvement")
        etat_precedent = etat
    time.sleep_ms(100)
