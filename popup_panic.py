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
import time
import tkinter as tk

from panneau import Panneau
from popup import Popup
from rapport import afficher_console
from reglages import FPS, GRANDE, MAX_POPUPS, PETITE
from scenes import SCENES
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
        self.souris = (0, 0)
        self.panneau = Panneau(self)
        self.t = time.perf_counter()
        self.images = 0
        self.numero = -1
        self.suivante()
        self.root.bind_all("<space>", lambda e: self.suivante())
        self.tick()
        self.root.mainloop()

    # ---------- Sortie ----------
    def tick(self):
        """Le cœur du programme : 60 fois par seconde."""
        if self.sortie.demandee:
            self.quit()
            return
        debut = time.perf_counter()
        dt = min(debut - self.t, 0.05)
        self.t = debut
        self.souris = self.root.winfo_pointerxy()
        self.scene.age += dt
        self.scene.bouger(dt)
        if self.scene.age > self.scene.duree:
            self.suivante()
        for i, popup in enumerate(self.popups):
            popup.grandir(dt)
            popup.placer()
            # L'intérieur est redessiné une image sur 8, chacune son tour
            if (self.images + i) % 8 == 0:
                popup.dessiner(debut)
        self.images += 1
        if self.images % 30 == 0:
            self.panneau.au_dessus()
            self.panneau.ecrire(f"Pop-up : {len(self.popups)} / {MAX_POPUPS} maximum\nScène : {self.scene.nom} (Espace = suivante)")
        passe = time.perf_counter() - debut
        self.root.after(max(1, round((1 / FPS - passe) * 1000)), self.tick)

    def suivante(self):
        """Passe à la scène suivante."""
        self.numero = (self.numero + 1) % len(SCENES)
        self.scene = SCENES[self.numero](self)
        for p in self.popups:
            p.but_w, p.but_h = PETITE if self.scene.petites else GRANDE

    def quit(self):
        self.sortie.arreter()
        afficher_console()
        self.root.destroy()

    # ---------- Les pop-up ----------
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
