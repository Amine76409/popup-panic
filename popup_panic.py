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

import math
import random
import time
import tkinter as tk

from panneau import Panneau
from popup import Popup
from rapport import afficher_console
from reglages import FLEE_DISTANCE, FPS, MAX_POPUPS, SPAWN_MS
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
        self.panneau = Panneau(self)
        self.t = time.perf_counter()
        self.images = 0
        self.tick()
        self.spawn()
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
        self.bouger(dt)
        for i, popup in enumerate(self.popups):
            popup.grandir(dt)
            popup.placer()
            # L'intérieur est redessiné une image sur 8, chacune son tour
            if (self.images + i) % 8 == 0:
                popup.dessiner(debut)
        self.images += 1
        if self.images % 30 == 0:
            self.panneau.au_dessus()
            self.panneau.ecrire(f"Pop-up : {len(self.popups)} / {MAX_POPUPS} maximum")
        passe = time.perf_counter() - debut
        self.root.after(max(1, round((1 / FPS - passe) * 1000)), self.tick)

    def bouger(self, dt):
        """Les pop-up glissent, et rebondissent sur les bords de l'écran."""
        sx, sy = self.root.winfo_pointerxy()
        for p in self.popups:
            # La souris repousse les pop-up, comme deux aimants
            dx, dy = p.x - sx, p.y - sy
            distance = math.hypot(dx, dy) or 1
            if distance < FLEE_DISTANCE:
                force = (1 - distance / FLEE_DISTANCE) * 9000 * dt
                p.vx += dx / distance * force
                p.vy += dy / distance * force
            p.x += p.vx * dt
            p.y += p.vy * dt
            if not p.w / 2 < p.x < self.sw - p.w / 2:
                p.x = min(max(p.x, p.w / 2), self.sw - p.w / 2)
                p.vx = -p.vx
            if not p.h / 2 < p.y < self.sh - p.h / 2:
                p.y = min(max(p.y, p.h / 2), self.sh - p.h / 2)
                p.vy = -p.vy
            p.vx *= 1 - 1.5 * dt
            p.vy *= 1 - 1.5 * dt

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
