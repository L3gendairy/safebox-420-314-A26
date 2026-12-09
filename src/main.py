# main.py -- Point d'entrée de SafeBox
# Mettre TEST = None pour lancer le coffre, ou le nom d'un test (ex. "test_servo") pour lancer ce test.
TEST = None

if TEST:
    print("Lancement de", TEST)
    __import__("tests." + TEST)
else:
    import time
    from encoder import Molette
    from presence import Presence
    from safebox import SafeBox

    molette = Molette()
    presence = Presence()
    coffre = SafeBox(presence)
    try:
        while True:
            presence.update()
            coffre.surveiller()
            evenement = molette.lire()
            if evenement:
                coffre.traiter(evenement)
            time.sleep_ms(1)
    except KeyboardInterrupt:
        print("\nArrêt de SafeBox")