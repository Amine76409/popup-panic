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

from options import lire_options
from panneau import Panneau
from popup import Popup
from rapport import Rapport, afficher_console
from reglages import DUREE_MAX, FPS, GRANDE, MAX_POPUPS, PETITE
from scenes import SCENES
from sons import Sons
from sortie import Sortie


class PopupApp:
    def __init__(self, options):
        self.limite = min(options.max, MAX_POPUPS)       # jamais plus que le maximum
        self.root = tk.Tk()
        self.root.withdraw()                 # fenêtre chef d'orchestre, cachée
        self.popups = []
        self.sortie = Sortie(self.root)
        self.sw = self.root.winfo_screenwidth()
        self.sh = self.root.winfo_screenheight()

        print("[DEMO] Popup Panic lancé — ceci est une démonstration sans danger.")
        self.souris = (0, 0)
        self.panneau = Panneau(self)
        self.t = self.depart = time.perf_counter()
        self.images = 0
        self.sons = Sons(not options.silence)
        self.numero = -1
        self.rapport = None
        self.creees = self.maximum = 0
        self.score = 0
        self.gagne = False
        self.detruites = 0        # pop-up détruites pendant le jeu
        if options.jeu:
            self.numero = len(SCENES) - 2
            for _ in range(self.limite):
                self.ajouter()
        self.suivante()
        self.root.bind_all("<space>", lambda e: self.suivante())
        self.tick()
        self.root.mainloop()

    # ---------- Sortie ----------
    def tick(self):
        """Le cœur du programme : 60 fois par seconde."""
        if time.perf_counter() - self.depart > DUREE_MAX:
            self.sortie.demander()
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
            self.panneau.ecrire(f"Pop-up : {len(self.popups)} / {self.limite} maximum\n{self.scene.nom}\n{self.scene.info()}")
        passe = time.perf_counter() - debut
        self.root.after(max(1, round((1 / FPS - passe) * 1000)), self.tick)

    def suivante(self):
        """Passe à la scène suivante."""
        self.numero += 1
        if self.numero >= len(SCENES):
            self.sortie.demander()               # le spectacle est fini
            return
        self.sons.jouer("scene")
        self.scene = SCENES[self.numero](self)
        for p in self.popups:
            p.but_w, p.but_h = PETITE if self.scene.petites else GRANDE

    def quit(self):
        self.sortie.arreter()
        afficher_console()
        duree = time.perf_counter() - self.depart
        for popup in self.popups:
            popup.detruire()
        self.popups = []
        self.panneau.win.destroy()
        self.root.unbind_all("<space>")
        self.rapport = Rapport(self, duree)

    # ---------- Les pop-up ----------
    def ajouter(self):
        """La seule façon de créer une pop-up : le maximum est vérifié ici."""
        if len(self.popups) < self.limite:
            self.popups.append(Popup(self, random.uniform(150, self.sw - 150), random.uniform(80, self.sh - 80)))
            self.creees += 1
            self.maximum = max(self.maximum, len(self.popups))

    def enlever(self, popup):
        if popup in self.popups:
            self.popups.remove(popup)
            popup.detruire()


if __name__ == "__main__":
    PopupApp(lire_options())
