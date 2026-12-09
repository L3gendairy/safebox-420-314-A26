# safebox.py -- Machine à états du coffre SafeBox
# États : FERMÉ, SAISIE, OUVERT, BLOQUÉ, ALARME (scénarios 1, 2 et 3)
import time

import config
import encoder
import matrix as icones

FERME = "FERMÉ"
SAISIE = "SAISIE"
OUVERT = "OUVERT"
BLOQUE = "BLOQUÉ"
ALARME = "ALARME"


class SafeBox:
    def __init__(self, display, matrice, lock, feedback, presence):
        self.display = display
        self.matrice = matrice
        self.lock = lock
        self.feedback = feedback
        self.presence = presence

        self.code_secret = config.CODE_DEFAUT
        self.etat = None
        self.chiffre = 0            # chiffre en cours de sélection
        self.saisie = ""            # chiffres déjà validés
        self.essais = config.ESSAIS_MAX
        self.debut_blocage = 0
        self.fin_message = None     # moment où effacer un message temporaire
        self.saisie_alarme = False  # True quand on entre le code pendant l'alarme
        self.debut_blocage_alarme = None  # compte à rebours pendant l'alarme (plus d'essais)
        self.dernier_affichage = None

        self.lock.verrouiller()
        self.aller_a(FERME)

    # ------------------------------------------------------------------ outils
    def aller_a(self, nouvel_etat):
        print("[", self.etat, "->", nouvel_etat, "]")
        self.etat = nouvel_etat
        self.dernier_affichage = None

        if nouvel_etat == FERME:
            self.lock.verrouiller()
            self.feedback.arreter_alarme()
            self.matrice.effacer()
            self.message("Verrouille")   # s'efface tout seul après quelques secondes
        elif nouvel_etat == SAISIE:
            self.chiffre = 0
            self.saisie = ""
            self.matrice.afficher(icones.CADENAS_FERME)
            self.afficher_saisie()
        elif nouvel_etat == OUVERT:
            self.lock.ouvrir()
            self.feedback.bip(2)
            self.matrice.afficher(icones.CADENAS_OUVERT)
            self.display.afficher("Ouvert", "", "Appui long :", "verrouiller")
        elif nouvel_etat == BLOQUE:
            self.debut_blocage = time.ticks_ms()
            self.feedback.bip(3)
            self.matrice.afficher(icones.CROIX)
        elif nouvel_etat == ALARME:
            self.lock.verrouiller()
            self.saisie_alarme = False
            self.debut_blocage_alarme = None
            self.chiffre = 0
            self.saisie = ""
            self.feedback.demarrer_alarme()
            self.matrice.afficher(icones.ALERTE)
            self.display.afficher("EFFRACTION !", "", "Tournez pour", "entrer le code")

    def afficher_saisie(self, titre="Code:"):
        cases = ["*"] * len(self.saisie) + [str(self.chiffre)]
        cases += ["_"] * (config.LONGUEUR_CODE - len(cases))
        ligne = " ".join(cases)
        essais = "Essais: " + str(self.essais)
        self.display.afficher(titre, ligne, "", essais)
        print(titre, ligne, "|", essais)

    def message(self, l1, l2="", duree_ms=config.MESSAGE_MS):
        self.display.afficher(l1, l2)
        print(l1, l2)
        self.fin_message = time.ticks_add(time.ticks_ms(), duree_ms)

    def saisir(self, evenement):
        """Gère tourner / appui court / appui long pour entrer un code.
        Retourne le code complet quand 4 chiffres sont entrés, sinon None."""
        if evenement == encoder.TOURNE_DROITE:
            self.chiffre = (self.chiffre + 1) % 10
        elif evenement == encoder.TOURNE_GAUCHE:
            self.chiffre = (self.chiffre - 1) % 10
        elif evenement == encoder.APPUI_COURT:
            self.saisie += str(self.chiffre)
            self.chiffre = 0
            self.feedback.bip(1, 50)
            if len(self.saisie) == config.LONGUEUR_CODE:
                code = self.saisie
                self.saisie = ""
                return code
        elif evenement == encoder.APPUI_LONG:
            self.saisie = ""
            self.chiffre = 0
        return None

    # ---------------------------------------------------------- boucle principale
    def mettre_a_jour(self, evenement):
        """À appeler à chaque tour de boucle, avec l'événement de la molette (ou None)."""
        self.feedback.mettre_a_jour()

        # Fin d'un message temporaire : on réaffiche la saisie
        if self.fin_message is not None and time.ticks_diff(time.ticks_ms(), self.fin_message) >= 0:
            self.fin_message = None
            if self.etat == SAISIE:
                self.afficher_saisie()
            elif self.etat == FERME:
                self.display.eteindre()   # coffre au repos : écran éteint

        # Effraction : mouvement dans le coffre alors qu'il est verrouillé
        if self.etat in (FERME, SAISIE, BLOQUE) and self.presence.mouvement():
            self.aller_a(ALARME)
            return

        if self.etat == FERME:
            self.etat_ferme(evenement)
        elif self.etat == SAISIE:
            self.etat_saisie(evenement)
        elif self.etat == OUVERT:
            self.etat_ouvert(evenement)
        elif self.etat == BLOQUE:
            self.etat_bloque()
        elif self.etat == ALARME:
            self.etat_alarme(evenement)

    # --------------------------------------------------------------- les états
    def etat_ferme(self, evenement):
        if evenement in (encoder.TOURNE_DROITE, encoder.TOURNE_GAUCHE):
            self.aller_a(SAISIE)
            if not self.presence.pret():
                print("PIR en stabilisation :", self.presence.secondes_restantes(), "s")

    def etat_saisie(self, evenement):
        if evenement is None:
            return
        code = self.saisir(evenement)
        if code is None:
            if self.fin_message is None:
                self.afficher_saisie()
            return
        if code == self.code_secret:
            self.essais = config.ESSAIS_MAX
            self.aller_a(OUVERT)
        else:
            self.essais = max(self.essais - 1, 0)
            if self.essais <= 0:
                self.aller_a(BLOQUE)
            else:
                self.feedback.bip(1, 400)
                self.matrice.afficher(icones.CROIX)
                self.message("Code refuse", "Essais: " + str(self.essais))

    def etat_ouvert(self, evenement):
        if evenement == encoder.APPUI_LONG:
            self.feedback.bip(1)
            self.aller_a(FERME)
            print("Coffre verrouillé")

    def etat_bloque(self):
        ecoule = time.ticks_diff(time.ticks_ms(), self.debut_blocage) // 1000
        reste = config.BLOCAGE_S - ecoule
        if reste <= 0:
            self.essais = config.ESSAIS_MAX
            self.aller_a(SAISIE)
        elif reste != self.dernier_affichage:
            self.dernier_affichage = reste
            self.display.afficher("BLOQUE", "", "Attendez " + str(reste) + " s")
            print("Bloqué :", reste, "s")

    def etat_alarme(self, evenement):
        # Plus d'essais pendant l'alarme : compte à rebours, la molette est ignorée
        if self.debut_blocage_alarme is not None:
            ecoule = time.ticks_diff(time.ticks_ms(), self.debut_blocage_alarme) // 1000
            reste = config.BLOCAGE_S - ecoule
            if reste <= 0:
                self.debut_blocage_alarme = None
                self.essais = config.ESSAIS_MAX
                self.saisie = ""
                self.chiffre = 0
                self.afficher_saisie("ALARME - Code:")
            elif reste != self.dernier_affichage:
                self.dernier_affichage = reste
                self.display.afficher("EFFRACTION !", "BLOQUE", "Attendez " + str(reste) + " s")
                print("Alarme bloquée :", reste, "s")
            return

        if evenement is None:
            return
        if not self.saisie_alarme:
            self.saisie_alarme = True     # premier geste : on commence la saisie
            self.afficher_saisie("ALARME - Code:")
            return
        code = self.saisir(evenement)
        if code is None:
            self.afficher_saisie("ALARME - Code:")
        elif code == self.code_secret:
            self.essais = config.ESSAIS_MAX   # alarme désactivée : 3 essais rétablis
            self.feedback.arreter_alarme()
            self.aller_a(FERME)
            self.message("Alarme", "desactivee")
        else:
            self.essais -= 1
            print("Mauvais code, l'alarme continue. Essais :", max(self.essais, 0))
            if self.essais <= 0:
                self.essais = 0
                self.debut_blocage_alarme = time.ticks_ms()   # compte à rebours
                self.dernier_affichage = None
            else:
                self.afficher_saisie("ALARME - Code:")
