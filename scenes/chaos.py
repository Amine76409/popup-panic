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


class Serpent(Scene):
    """Un serpent qui poursuit la souris."""
    nom = "Serpent"
    petites = True
    duree = 11

    def commencer(self):
        self.traces = []

    def bouger(self, dt):
        # La tête suit la souris en faisant des zigzags
        tete = self.app.popups[0]
        sx, sy = self.app.souris
        a = math.atan2(sy - tete.y, sx - tete.x) + math.sin(self.age * 5) * 0.9
        tete.x += math.cos(a) * 520 * dt
        tete.y += math.sin(a) * 520 * dt
        self.traces.insert(0, (tete.x, tete.y))
        del self.traces[900:]
        # Le corps passe exactement là où la tête est passée
        for i, p in enumerate(self.app.popups[1:], 1):
            x, y = self.traces[min(i * 5, len(self.traces) - 1)]
            self.viser(p, x, y, dt, force=160)


class Avalanche(Scene):
    """La gravité s'allume : tout tombe et s'empile. La souris fait des trous."""
    nom = "Avalanche"
    petites = True
    duree = 10

    def commencer(self):
        for p in self.app.popups:
            p.vx, p.vy = random.uniform(-250, 250), random.uniform(-900, 0)

    def bouger(self, dt):
        popups = self.app.popups
        for p in popups:
            p.vy += 1500 * dt
            self.fuir(p, dt, force=16000)
            self.glisser(p, dt, frein=0.8, rebond=0.45)
        # Deux fenêtres ne peuvent pas être au même endroit : on les sépare
        for i, a in enumerate(popups):
            for b in popups[i + 1:]:
                dx, dy = b.x - a.x, b.y - a.y
                px, py = (a.w + b.w) / 2 - abs(dx), (a.h + b.h) / 2 - abs(dy)
                if px <= 0 or py <= 0:
                    continue
                if px < py:
                    pousse = math.copysign(px / 2, dx)
                    a.x, b.x = a.x - pousse, b.x + pousse
                    a.vx, b.vx = b.vx * 0.5, a.vx * 0.5
                else:
                    pousse = math.copysign(py / 2, dy)
                    a.y, b.y = a.y - pousse, b.y + pousse
                    a.vy, b.vy = b.vy * 0.5, a.vy * 0.5


class Explosion(Scene):
    """Tout se rassemble au centre, tremble... et explose."""
    nom = "Explosion"
    duree = 7

    def commencer(self):
        self.explose = False

    def bouger(self, dt):
        for p in self.app.popups:
            if self.age < 2.5:
                tremble = self.age * 14
                self.viser(p, self.milieu[0] + random.uniform(-tremble, tremble),
                           self.milieu[1] + random.uniform(-tremble, tremble), dt)
            else:
                if not self.explose:
                    a, v = random.uniform(0, 2 * math.pi), random.uniform(1500, 3800)
                    p.vx, p.vy = math.cos(a) * v, math.sin(a) * v
                self.glisser(p, dt, frein=0.9, rebond=0.8)
        if self.age >= 2.5 and not self.explose:
            self.explose = True
            self.app.sons.jouer("boum")
