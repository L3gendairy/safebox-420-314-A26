# Test de la photorésistance (module Keyestudio) sur A0 : lecture analogique
from machine import Pin, ADC
import time

ldr = ADC(Pin(Pin.board.A0))
ldr.atten(ADC.ATTN_11DB)  # plage de 0 à environ 3.3 V

print("Lecture de la photorésistance (Ctrl+C pour arrêter)")
print("Cachez le capteur avec la main : la valeur doit changer.")

while True:
    valeur = ldr.read_u16()                     # 0 à 65535
    pourcentage = valeur * 100 // 65535
    print("Valeur brute :", valeur, "| Lumière :", pourcentage, "%")
    time.sleep_ms(200)
