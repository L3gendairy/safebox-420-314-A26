# main.py -- Point d'entrée de SafeBox (démarre tout seul à la mise sous tension)
# TEST = None : autotest puis coffre. TEST = "test_servo" (par ex.) : lance seulement ce test.
TEST = None

if TEST:
    print("Lancement de", TEST)
    __import__("tests." + TEST)
else:
    from machine import Pin, I2C
    import time

    import config
    from encoder import Molette
    from display import Display
    from matrix import Matrix
    from lock import Lock
    from feedback import Feedback
    from presence import Presence
    from safebox import SafeBox

    print("\n===== SafeBox : autotest au démarrage =====")
    i2c = I2C(0, sda=Pin(getattr(Pin.board, config.BROCHE_SDA)),
              scl=Pin(getattr(Pin.board, config.BROCHE_SCL)), freq=config.FREQ_I2C)
    print("Adresses I2C (A4/A5) :", [hex(a) for a in i2c.scan()])

    molette = Molette()
    feedback = Feedback()
    display = Display(i2c)
    matrice = Matrix(i2c)
    lock = Lock()
    presence = Presence()

    # Rapport de l'autotest : ce qui est branché ou non
    print("OLED      :", "OK" if display.ecran else "absent")
    print("Matrice   :", "OK" if matrice.ok else "absente")
    print("Molette   : CLK", molette.clk.value(), "| DT", molette.dt.value(), "| SW", molette.bouton.value(),
          "(1 1 1 = au repos)")
    print("Servo     : envoyé à 0° (verrouillé)")
    print("PIR       : stabilisation", config.PIR_STABILISATION_S, "s")
    display.afficher("SafeBox", "Autotest OK", "", "Tournez la molette")
    time.sleep(2)                       # laisse le temps de lire l'écran d'autotest
    print("===== Prêt : tournez la molette, code", config.CODE_DEFAUT, "=====\n")

    coffre = SafeBox(display, matrice, lock, feedback, presence)
    try:
        while True:
            coffre.mettre_a_jour(molette.lire())
            time.sleep_ms(1)
    except KeyboardInterrupt:
        print("\nArrêt de SafeBox")
    finally:
        feedback.eteindre()
