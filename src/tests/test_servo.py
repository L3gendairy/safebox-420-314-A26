# Test du servomoteur SG90 sur D5 : 0°, 90°, puis retour à 0°
from machine import Pin, PWM
import time

# Largeurs d'impulsion du SG90, en nanosecondes
DUTY_MIN = 500_000     # 0°
DUTY_MAX = 2_500_000   # 180°

servo = PWM(Pin(Pin.board.D5), freq=50)  # période de 20 ms


def aller_a(angle):
    """Place le servo à l'angle demandé (0 à 180 degrés)."""
    servo.duty_ns(DUTY_MIN + (DUTY_MAX - DUTY_MIN) * angle // 180)
    print("Angle :", angle)


for angle in (0, 90, 0):
    aller_a(angle)
    time.sleep(1)  # laisser le temps au servo d'arriver

servo.deinit()  # arrêter le signal PWM
print("Test du servo terminé")
