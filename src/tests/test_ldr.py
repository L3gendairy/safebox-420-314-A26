# Test de la photorésistance (module Keyestudio) sur A0 : lecture analogique
from machine import Pin, ADC
import time

ldr = ADC(Pin(Pin.board.A0))
ldr.atten(ADC.ATTN_11DB)  # plage de 0 à environ 3.3 V

print("Lecture de la photorésistance (Ctrl+C pour arrêter)")
print("Cachez le capteur avec la main : la valeur doit changer.")

while True:
    valeur = ldr.read()                         # 0 à 4095 (12 bits)
    pourcentage = int(valeur * 100 / 4095)
    print("Valeur brute :", valeur, "| Niveau :", pourcentage, "%")
    time.sleep_ms(200)