# Test du buzzer actif Keyestudio sur D6 : 3 bips
from machine import Pin
import time

buzzer = Pin(Pin.board.D6, Pin.OUT, value=0)  # silencieux au départ

for numero in range(1, 4):
    print("Bip", numero)
    buzzer.value(1)    # un buzzer actif sonne dès qu'il est alimenté
    time.sleep_ms(200)
    buzzer.value(0)
    time.sleep_ms(200)

print("Test du buzzer terminé")
