"""La revanche : c'est toi qui chasses les pop-up."""

import math
import random

from contenus import Boss
from reglages import GRANDE
from scenes.base import Scene

VIE_BOSS = 12


class Chasse(Scene):
    """Clique dessus pour les détruire avant la fin du temps."""
    nom = "À TOI DE JOUER : clique pour les détruire !"
    duree = 40

    def commencer(self):
        self.score = self.combo = self.meilleur = 0
        self.dernier = -9.0
        self.boss = None
        self.vie = VIE_BOSS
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
            if self.boss is None:
                self.appeler_boss()
            else:
                self.app.gagne = True
                self.age = self.duree + 1        # le boss est battu : c'est gagné

    def appeler_boss(self):
        self.app.ajouter()
        self.boss = self.app.popups[0]
        self.boss.contenu = Boss(self)
        self.boss.x, self.boss.y = self.milieu
        self.boss.but_w, self.boss.but_h = 560, 300
        self.boss.vx, self.boss.vy = 300, 220
        self.age = min(self.age, self.duree - 15)            # au moins 15 secondes pour le battre

    def toucher(self, popup):
        if popup is self.boss and self.vie > 1:
            # Le boss encaisse, rétrécit et accélère
            self.vie -= 1
            popup.but_w, popup.but_h = popup.but_w * 0.93, popup.but_h * 0.93
            a = random.uniform(0, 2 * math.pi)
            popup.vx, popup.vy = math.cos(a) * 420, math.sin(a) * 420
            self.score += 50
            self.app.sons.jouer("touche")
            return
        # Deux clics rapides à la suite : les points sont multipliés
        self.combo = self.combo + 1 if self.age - self.dernier < 1.2 else 1
        self.meilleur = max(self.meilleur, self.combo)
        self.dernier = self.age
        self.score += 1000 if popup is self.boss else 100 * self.combo
        self.app.score = self.score
        self.app.detruites += 1
        self.app.sons.jouer("gagne" if popup is self.boss else "pop")
        self.app.enlever(popup)

    def info(self):
        if self.boss:
            return f"BOSS ! Vie : {self.vie}   Temps : {max(0, self.duree - self.age):.0f} s"
        return f"Score : {self.score}   Temps : {max(0, self.duree - self.age):.0f} s"
