"""Les scènes en désordre."""

import math
import random

from reglages import SPAWN_MS
from scenes.base import Scene


class Invasion(Scene):
    """1, 2, 4, 8, 16... elles doublent et remplissent l'écran."""
    nom = "Invasion"
    duree = 9

    def commencer(self):
        self.prochaine = 0.0

    def bouger(self, dt):
        if self.age > self.prochaine:
            self.prochaine = self.age + SPAWN_MS / 1000
            for _ in range(max(1, len(self.app.popups))):
                self.app.ajouter()
        for p in self.app.popups:
            self.fuir(p, dt)
            self.glisser(p, dt)


class Rebonds(Scene):
    """Elles rebondissent partout, comme le vieux logo DVD."""
    nom = "Rebonds"

    def commencer(self):
        for p in self.app.popups:
            a, v = random.uniform(0, 2 * math.pi), random.uniform(350, 800)
            p.vx, p.vy = math.cos(a) * v, math.sin(a) * v

    def bouger(self, dt):
        for p in self.app.popups:
            self.glisser(p, dt, frein=0)
