"""Les figures : 50 fenêtres qui dessinent ensemble."""

import math

from scenes.base import Scene


class Figure(Scene):
    """Une figure = une fonction qui dit où va la pop-up numéro i."""
    petites = True

    def point(self, i, n, t):
        raise NotImplementedError

    def bouger(self, dt):
        n = len(self.app.popups)
        for i, p in enumerate(self.app.popups):
            x, y = self.point(i, n, self.age)
            self.viser(p, x, y, dt)


class Cercle(Figure):
    """Deux anneaux qui tournent dans des sens opposés."""
    nom = "Portail"

    def point(self, i, n, t):
        dehors = i % 3 != 0
        a = i / n * 2 * math.pi * (1 if dehors else 3) + t * (0.7 if dehors else -1.4)
        r = self.rayon * (1.05 if dehors else 0.45) * (1 + 0.08 * math.sin(t * 3))
        return self.milieu[0] + math.cos(a) * r * 1.35, self.milieu[1] + math.sin(a) * r


class Vague(Figure):
    """Un tapis de fenêtres qui ondule."""
    nom = "Vague"

    def point(self, i, n, t):
        colonnes = 10
        c, l = i % colonnes, i // colonnes
        lignes = max(1, math.ceil(n / colonnes))
        x = (c + 0.5) / colonnes * self.app.sw
        y = self.milieu[1] + (l - (lignes - 1) / 2) * 105
        return x, y + math.sin(c * 0.7 - t * 3.2 + l * 0.4) * self.rayon * 0.32


class Coeur(Figure):
    """Un cœur qui bat."""
    nom = "Cœur"

    def point(self, i, n, t):
        a = i / n * 2 * math.pi + t * 0.25
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        battement = 1 + 0.16 * math.exp(-((t * 1.2) % 1) * 5)
        k = self.rayon / 15.5 * battement
        return self.milieu[0] + x * k * 1.25, self.milieu[1] - y * k


class Galaxie(Figure):
    """Une spirale à trois bras."""
    nom = "Galaxie"

    def point(self, i, n, t):
        r = ((i + 1) / n) ** 0.6
        a = i % 3 * 2 * math.pi / 3 + r * 4 - t * (1.6 - r)
        return (self.milieu[0] + math.cos(a) * r * self.rayon * 1.9,
                self.milieu[1] + math.sin(a) * r * self.rayon * 1.1)


LETTRES = {
    "S": ("###", "#..", "###", "..#", "###"),
    "T": ("###", ".#.", ".#.", ".#.", ".#."),
    "O": ("###", "#.#", "#.#", "#.#", "###"),
    "P": ("###", "#.#", "###", "#..", "#.."),
}


def pixels(mot):
    """Les cases à remplir pour écrire un mot : une fenêtre par case."""
    return [(k * 4 + c, l) for k, lettre in enumerate(mot)
            for l, ligne in enumerate(LETTRES[lettre]) for c, case in enumerate(ligne) if case == "#"]


class MotDePasse(Figure):
    """Les fenêtres écrivent STOP : c'est la solution !"""
    nom = "S.T.O.P"
    duree = 9

    def commencer(self):
        self.cases = pixels("STOP")

    def point(self, i, n, t):
        if i >= len(self.cases):                 # celles en trop tournent autour
            a = i * 0.6 + t
            return self.milieu[0] + math.cos(a) * self.app.sw * 0.47, self.milieu[1] + math.sin(a) * self.app.sh * 0.46
        c, l = self.cases[i]
        pas_x, pas_y = self.app.sw * 0.86 / 15, min(self.app.sh * 0.7 / 5, 110)
        saut = max(0, math.sin(t * 4 - c * 0.35)) ** 4 * 26
        return self.milieu[0] + (c - 7) * pas_x, self.milieu[1] + (l - 2) * pas_y - saut
