"""Les figures en 3D."""

import math

from scenes.base import Scene


class Volume(Scene):
    """Une figure en 3D : loin = petite fenêtre, près = grande fenêtre."""
    petites = True
    duree = 10

    def point3d(self, i, n, t):
        raise NotImplementedError

    def bouger(self, dt):
        n = len(self.app.popups)
        profondeurs = []
        for i, p in enumerate(self.app.popups):
            x, y, z = self.point3d(i, n, self.age)
            taille = 1 / (1.9 + z)                       # la perspective
            self.viser(p, self.milieu[0] + x * taille * self.rayon * 2,
                       self.milieu[1] + y * taille * self.rayon * 2, dt, force=70)
            p.but_w, p.but_h = 215 * taille, 150 * taille
            profondeurs.append((z, i))
        # De temps en temps, on remet les plus proches devant
        if int(self.age * 6) != int((self.age - dt) * 6):
            for _, i in sorted(profondeurs, reverse=True)[-12:]:
                self.app.popups[i].win.lift()


class Sphere(Volume):
    """Une boule de fenêtres qui tourne en 3D."""
    nom = "Sphère 3D"

    def point3d(self, i, n, t):
        # La spirale de Fibonacci : des points bien répartis sur une boule
        y = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(1 - y * y)
        a = i * 2.39996 + t * 0.9
        x, z = math.cos(a) * r, math.sin(a) * r
        penche = 0.45
        return x, y * math.cos(penche) - z * math.sin(penche), y * math.sin(penche) + z * math.cos(penche)


class ADN(Volume):
    """Une double hélice."""
    nom = "ADN"

    def point3d(self, i, n, t):
        brin = i % 2
        x = ((i // 2) / max(1, (n - 1) // 2) - 0.5) * 2.5
        a = x * 2.6 + t * 1.8 + brin * math.pi
        return x, math.sin(a) * 0.62, math.cos(a) * 0.62
