"""
Popup Panic — démonstration pédagogique (initiation aux dangers d'internet).

But : montrer, de façon spectaculaire mais SANS DANGER, ce que fait un
fichier piégé qui ouvre plein de pop-up :
  - les pop-up doublent à chaque ouverture et remplissent vite l'écran,
  - elles fuient la souris,
  - de fausses alertes "VIRUS DETECTED" s'affichent.

Pourquoi c'est une démo responsable (et pas un vrai malware) :
  >>> il y a un nombre MAXIMUM de pop-up (MAX_POPUPS) : le PC ne gèle jamais.
  >>> il y a toujours une sortie : le mot de passe "stop".

Sortie :
  - tape le mot de passe "stop" (partout si la librairie keyboard est installée,
    sinon quand une fenêtre du programme est active) ;
  - Échap reste en secours UNIQUEMENT si keyboard n'est pas installé.

Pour taper "stop" depuis n'importe où :  pip install keyboard

Lancer :  python popup_panic.py

Projet perso / portfolio cyber — démonstration d'automatisation d'interface.
"""

import random
import tkinter as tk

from popup import Popup
from rapport import afficher_console
from reglages import MAX_POPUPS, SPAWN_MS
from sortie import Sortie


class PopupApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()                 # fenêtre chef d'orchestre, cachée
        self.popups = []
        self.sortie = Sortie(self.root)
        self.sw = self.root.winfo_screenwidth()
        self.sh = self.root.winfo_screenheight()

        print("[DEMO] Popup Panic lancé — ceci est une démonstration sans danger.")
        self.surveiller()
        self.spawn()
        self.root.mainloop()

    # ---------- Sortie ----------
    def surveiller(self):
        """Regarde 20 fois par seconde si on a tapé le mot de passe."""
        if self.sortie.demandee:
            self.quit()
        else:
            self.root.after(50, self.surveiller)

    def quit(self):
        self.sortie.arreter()
        afficher_console()
        self.root.destroy()

    # ---------- Les pop-up ----------
    def spawn(self):
        """Double le nombre de pop-up à chaque tour, jusqu'au maximum."""
        current = len(self.popups)
        target = min(MAX_POPUPS, max(1, current * 2))    # 1, 2, 4, 8, 16... plafonné
        for _ in range(target - current):
            self.ajouter()
        if len(self.popups) < MAX_POPUPS:
            self.root.after(SPAWN_MS, self.spawn)

    def ajouter(self):
        """La seule façon de créer une pop-up : le maximum est vérifié ici."""
        if len(self.popups) < MAX_POPUPS:
            self.popups.append(Popup(self, random.uniform(150, self.sw - 150), random.uniform(80, self.sh - 80)))

    def fermee(self, popup):
        self.popups.remove(popup)
        popup.detruire()
        self.ajouter()


if __name__ == "__main__":
    PopupApp()
