"""Une pop-up : une fenêtre qui a une position et une vitesse."""

import random
import tkinter as tk

from contenus import au_hasard
from reglages import GRANDE, TITLES

ROUGE, NOIR = "#ff1a1a", "#120000"


class Popup:
    def __init__(self, app, x, y):
        self.app = app
        self.x, self.y = x, y                 # le centre de la fenêtre
        self.vx = self.vy = 0.0
        self.w, self.h = 40.0, 24.0           # elle naît toute petite
        self.but_w, self.but_h = GRANDE
        self.place = None                     # dernière position envoyée à Windows
        self.contenu = au_hasard()
        self.hasard = random.random()

        self.win = tk.Toplevel(app.root)
        self.win.overrideredirect(True)       # on dessine nous-mêmes la barre du haut
        self.win.attributes("-topmost", True)
        self.win.configure(bg=ROUGE)
        barre = tk.Frame(self.win, bg=ROUGE, height=20)
        barre.pack(fill="x", padx=2, pady=(1, 0))
        barre.pack_propagate(False)
        croix = tk.Label(barre, text=" ✕ ", bg=ROUGE, fg="white", font=("Consolas", 10, "bold"))
        croix.pack(side="right")
        croix.bind("<Button-1>", lambda e: self.croix())
        tk.Label(barre, text=random.choice(TITLES), bg=ROUGE, fg="white",
                 font=("Consolas", 9, "bold")).pack(side="left")
        self.toile = tk.Canvas(self.win, bg=NOIR, bd=0, highlightthickness=0)
        self.toile.pack(fill="both", expand=True, padx=2, pady=(0, 2))
        self.toile.bind("<Button-1>", lambda e: self.clic())
        self.win.protocol("WM_DELETE_WINDOW", self.croix)      # Alt+F4
        self.placer()

    def dessiner(self, t):
        """Redessine l'intérieur (quelques fois par seconde, ça suffit)."""
        self.toile.delete("all")
        self.contenu.dessiner(self.toile, self.w - 4, self.h - 24, t)

    def croix(self):
        """On a voulu la fermer : la scène décide de ce qui se passe."""
        self.app.scene.toucher(self)

    def clic(self):
        """Un clic dedans : elle prend le clavier, pour que le mot de passe marche."""
        self.win.focus_force()
        if self.app.scene.nom.startswith("À TOI"):
            self.croix()

    def grandir(self, dt):
        """La taille change en douceur."""
        part = min(1, dt * 7)
        self.w += (self.but_w - self.w) * part
        self.h += (self.but_h - self.h) * part

    def placer(self):
        """Envoie la position à Windows, seulement si elle a changé."""
        place = (round(self.w), round(self.h), round(self.x - self.w / 2), round(self.y - self.h / 2))
        if place != self.place:
            self.place = place
            self.win.geometry("%dx%d%+d%+d" % place)

    def detruire(self):
        self.win.destroy()
