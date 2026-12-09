# safebox.py -- Machine à états du coffre (FERMÉ, SAISIE, OUVERT, affichage console + matrice)
import config
import encoder
from matrix import Matrix

FERME = "FERMÉ"
SAISIE = "SAISIE"
OUVERT = "OUVERT"


class SafeBox:
    def __init__(self):
        self.code_secret = config.CODE_DEFAUT
        self.etat = FERME
        self.chiffre = 0          # chiffre affiché par la molette
        self.saisie = ""          # chiffres déjà validés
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

    def afficher_saisie(self):
        masque = "* " * len(self.saisie)
        reste = "_ " * (config.LONGUEUR_CODE - len(self.saisie) - 1)
        print("Code:", masque + str(self.chiffre) + " " + reste)

    def traiter(self, evenement):
        """Fait évoluer l'état selon l'événement de la molette."""
        if self.etat == FERME:
            if evenement in (encoder.TOURNE_DROITE, encoder.TOURNE_GAUCHE):
                self.changer_etat(SAISIE)
                self.chiffre = 0
                self.saisie = ""
                self.afficher_saisie()

        elif self.etat == SAISIE:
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
                    self.verifier_code()
                else:
                    self.afficher_saisie()
            elif evenement == encoder.APPUI_LONG:
                print("Saisie annulée")
                self.saisie = ""
                self.chiffre = 0
                self.afficher_saisie()

        elif self.etat == OUVERT:
            if evenement == encoder.APPUI_LONG:
                self.changer_etat(FERME)
                print("Coffre verrouillé")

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