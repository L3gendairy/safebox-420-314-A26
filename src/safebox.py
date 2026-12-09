# safebox.py -- Machine à états du coffre (FERMÉ, SAISIE, OUVERT, ALARME)
import time

import config
import encoder
from matrix import Matrix

FERME = "FERMÉ"
SAISIE = "SAISIE"
OUVERT = "OUVERT"
ALARME = "ALARME"


class SafeBox:
    def __init__(self, presence=None):
        self.presence = presence
        self.code_secret = config.CODE_DEFAUT
        self.etat = FERME
        self.chiffre = 0          # chiffre affiché par la molette
        self.saisie = ""          # chiffres déjà validés
        self.ignore_pir_jusqua = time.ticks_ms()
        self.matrice = Matrix()
        self.matrice.effacer()    # FERMÉ : matrice éteinte
        print("[", self.etat, "] Coffre verrouillé. Tournez la molette.")

    def changer_etat(self, nouvel_etat):
        print("[", self.etat, "->", nouvel_etat, "]")
        self.etat = nouvel_etat
        if nouvel_etat == FERME:
            self.matrice.effacer()
        elif nouvel_etat == SAISIE:
            self.matrice.afficher("ferme")
        elif nouvel_etat == OUVERT:
            self.matrice.afficher("ouvert")
        elif nouvel_etat == ALARME:
            self.matrice.afficher("croix")

    def afficher_saisie(self):
        masque = "* " * len(self.saisie)
        reste = "_ " * (config.LONGUEUR_CODE - len(self.saisie) - 1)
        print("Code:", masque + str(self.chiffre) + " " + reste)

    def surveiller(self):
        """À appeler à chaque tour de boucle : déclenche l'alarme sur un mouvement."""
        if self.presence is None or self.etat != FERME:
            return
        if time.ticks_diff(time.ticks_ms(), self.ignore_pir_jusqua) < 0:
            return
        if self.presence.mouvement():
            self.saisie = ""
            self.chiffre = 0
            self.changer_etat(ALARME)
            print("*** EFFRACTION ! *** Tournez la molette et entrez le code.")

    def saisir(self, evenement):
        """Gère la saisie des chiffres. Retourne True quand le code est complet."""
        if evenement == encoder.TOURNE_DROITE:
            self.chiffre = (self.chiffre + 1) % 10
            self.afficher_saisie()
        elif evenement == encoder.TOURNE_GAUCHE:
            self.chiffre = (self.chiffre - 1) % 10
            self.afficher_saisie()
        elif evenement == encoder.APPUI_COURT:
            self.saisie += str(self.chiffre)
            self.chiffre = 0
            if len(self.saisie) == config.LONGUEUR_CODE:
                return True
            self.afficher_saisie()
        elif evenement == encoder.APPUI_LONG:
            print("Saisie annulée")
            self.saisie = ""
            self.chiffre = 0
            self.afficher_saisie()
        return False

    def traiter(self, evenement):
        """Fait évoluer l'état selon l'événement de la molette."""
        if self.etat == FERME:
            if evenement in (encoder.TOURNE_DROITE, encoder.TOURNE_GAUCHE):
                self.changer_etat(SAISIE)
                self.chiffre = 0
                self.saisie = ""
                self.afficher_saisie()

        elif self.etat == SAISIE:
            if self.saisir(evenement):
                self.verifier_code()

        elif self.etat == OUVERT:
            if evenement == encoder.APPUI_LONG:
                self.changer_etat(FERME)
                print("Coffre verrouillé")

        elif self.etat == ALARME:
            if self.saisir(evenement):
                self.verifier_code_alarme()

    def verifier_code(self):
        if self.saisie == self.code_secret:
            self.changer_etat(OUVERT)
            print("*** OUVERT ***  (appui long pour verrouiller)")
        else:
            print("Code refusé")
            self.matrice.afficher("croix")
            self.saisie = ""
            self.chiffre = 0
            self.afficher_saisie()

    def verifier_code_alarme(self):
        if self.saisie == self.code_secret:
            self.ignore_pir_jusqua = time.ticks_add(time.ticks_ms(), config.DELAI_APRES_ALARME_MS)
            self.changer_etat(FERME)       # le coffre reste verrouillé
            print("Alarme désactivée")
        else:
            print("Code refusé : l'alarme continue")
            self.saisie = ""
            self.chiffre = 0
            self.afficher_saisie()