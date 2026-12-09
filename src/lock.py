# lock.py -- Loquet : servomoteur SG90 en PWM 50 Hz
from machine import Pin, PWM
import config

DUTY_MIN = 500_000     # 0,5 ms -> 0°
DUTY_MAX = 2_500_000   # 2,5 ms -> 180°


class Lock:
    def __init__(self):
        self.servo = PWM(Pin(getattr(Pin.board, config.BROCHE_SERVO)), freq=50)
        self.verrouille = None
        self.verrouiller()

    def aller_a(self, angle):
        self.servo.duty_ns(DUTY_MIN + (DUTY_MAX - DUTY_MIN) * angle // 180)

    def verrouiller(self):
        self.aller_a(config.ANGLE_VERROUILLE)
        self.verrouille = True

    def ouvrir(self):
        self.aller_a(config.ANGLE_OUVERT)
        self.verrouille = False
