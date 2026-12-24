"""La revanche : c'est toi qui chasses les pop-up."""

import math
import random

from reglages import GRANDE
from scenes.base import Scene


class Chasse(Scene):
    """Clique dessus pour les détruire avant la fin du temps."""
    nom = "À TOI DE JOUER : clique pour les détruire !"
    duree = 40

    def commencer(self):
        self.score = 0
        self.app.ajouter()                       # au cas où il n'y en aurait plus
        for p in self.app.popups:
            p.but_w, p.but_h = GRANDE[0] * 0.75, GRANDE[1] * 0.75
            a, v = random.uniform(0, 2 * math.pi), random.uniform(120, 260)
            p.vx, p.vy = math.cos(a) * v, math.sin(a) * v

    def bouger(self, dt):
        for p in self.app.popups:
            self.fuir(p, dt, force=1300)         # elles fuient, mais pas trop vite
            self.glisser(p, dt, frein=0)
            vitesse = math.hypot(p.vx, p.vy)
            if vitesse > 420:
                p.vx, p.vy = p.vx * 420 / vitesse, p.vy * 420 / vitesse
        if not self.app.popups:
            self.age = self.duree + 1            # tout est détruit : c'est gagné

    def toucher(self, popup):
        self.score += 100
        self.app.detruites += 1
        self.app.enlever(popup)

    def info(self):
        return f"Score : {self.score}   Temps : {max(0, self.duree - self.age):.0f} s"
