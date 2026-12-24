"""Une pop-up : une fenêtre qui a une position et une vitesse."""

import random
import tkinter as tk

from reglages import LINES, TITLES


class Popup:
    def __init__(self, app, x, y, w=300, h=150):
        self.app = app
        self.x, self.y = x, y                 # le centre de la fenêtre
        self.vx = self.vy = 0.0
        self.w, self.h = w, h
        self.place = None                     # dernière position envoyée à Windows
        self.win = tk.Toplevel(app.root)
        self.win.configure(bg="#120000")
        self.win.attributes("-topmost", True)
        self.win.title(random.choice(TITLES))
        self.remplir()
        self.win.protocol("WM_DELETE_WINDOW", self.croix)
        self.placer()

    def remplir(self):
        frame = tk.Frame(self.win, bg="#ff1a1a", padx=2, pady=2)
        frame.pack(fill="both", expand=True)
        inner = tk.Frame(frame, bg="#120000")
        inner.pack(fill="both", expand=True)
        tk.Label(inner, text=random.choice(TITLES), fg="#ff3b3b", bg="#120000",
                 font=("Consolas", 13, "bold")).pack(pady=(12, 4))
        tk.Label(inner, text=random.choice(LINES), fg="#ff9a9a", bg="#120000",
                 font=("Consolas", 10)).pack()
        tk.Button(inner, text="OK", bg="#ff1a1a", fg="white", relief="flat",
                  width=10, command=self.croix).pack(pady=10)

    def croix(self):
        """On a voulu la fermer : une autre arrive à sa place."""
        self.app.fermee(self)

    def placer(self):
        """Envoie la position à Windows, seulement si elle a changé."""
        place = (round(self.w), round(self.h), round(self.x - self.w / 2), round(self.y - self.h / 2))
        if place != self.place:
            self.place = place
            self.win.geometry("%dx%d%+d%+d" % place)

    def detruire(self):
        self.win.destroy()
