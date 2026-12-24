"""La base de toutes les scènes."""

import math

from reglages import FLEE_DISTANCE


class Scene:
    nom = ""
    duree = 8            # secondes
    petites = False      # True = les pop-up rétrécissent

    def __init__(self, app):
        self.app = app
        self.age = 0.0
        self.milieu = app.sw / 2, app.sh / 2
        self.rayon = min(app.sw, app.sh) * 0.38
        self.commencer()

    def commencer(self):
        """Appelé une fois, au début de la scène."""

    def bouger(self, dt):
        """Appelé à chaque image."""

    def toucher(self, popup):
        """On a cliqué dans une pop-up, ou sur sa croix."""
        self.app.sons.jouer("pop")
        self.app.enlever(popup)
        self.app.ajouter()                       # une autre arrive à sa place

    def info(self):
        """Le texte du panneau."""
        return "Espace = scène suivante"

    # ----- Des outils pour les scènes -----
    def viser(self, p, x, y, dt, force=40):
        """Attire une pop-up vers un point, comme un ressort qui ne rebondit pas."""
        frein = 2 * math.sqrt(force)
        p.vx += ((x - p.x) * force - p.vx * frein) * dt
        p.vy += ((y - p.y) * force - p.vy * frein) * dt
        p.x += p.vx * dt
        p.y += p.vy * dt

    def fuir(self, p, dt, force=9000):
        """La souris repousse la pop-up, comme deux aimants."""
        sx, sy = self.app.souris
        dx, dy = p.x - sx, p.y - sy
        distance = math.hypot(dx, dy) or 1
        if distance < FLEE_DISTANCE:
            pousse = (1 - distance / FLEE_DISTANCE) * force * dt
            p.vx += dx / distance * pousse
            p.vy += dy / distance * pousse

    def glisser(self, p, dt, frein=1.5, rebond=1.0):
        """Avance tout droit et rebondit sur les bords de l'écran."""
        p.x += p.vx * dt
        p.y += p.vy * dt
        if not p.w / 2 <= p.x <= self.app.sw - p.w / 2:
            p.x = min(max(p.x, p.w / 2), self.app.sw - p.w / 2)
            p.vx *= -rebond
        if not p.h / 2 <= p.y <= self.app.sh - p.h / 2:
            p.y = min(max(p.y, p.h / 2), self.app.sh - p.h / 2)
            p.vy *= -rebond
        p.vx *= 1 - frein * dt
        p.vy *= 1 - frein * dt
