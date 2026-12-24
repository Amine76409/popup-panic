"""Tests sans écran : de fausses pop-up remplacent les vraies.  Lancer :  python -m unittest"""

import math
import unittest

from options import lire_options
from quiz import QUESTIONS
from reglages import MAX_POPUPS
from scenes import SCENES
from scenes.figures import pixels
from scenes.jeu import Chasse
from sons import SONS, fabriquer


class FausseFenetre:
    def lift(self):
        pass


class FaussePopup:
    def __init__(self, x, y):
        self.x, self.y, self.vx, self.vy = x, y, 0.0, 0.0
        self.w, self.h, self.but_w, self.but_h = 100, 70, 100, 70
        self.win, self.contenu = FausseFenetre(), None


class FauxSons:
    def jouer(self, nom):
        assert nom in SONS, nom


class FausseApp:
    sw, sh = 1920, 1080

    def __init__(self, nombre=MAX_POPUPS):
        self.popups, self.limite = [], nombre
        self.souris, self.sons = (900, 500), FauxSons()
        self.detruites = self.score = 0
        self.gagne = False
        for _ in range(nombre):
            self.ajouter()

    def ajouter(self):
        if len(self.popups) < self.limite:
            self.popups.append(FaussePopup(300 + 13 * len(self.popups), 400))

    def enlever(self, popup):
        self.popups.remove(popup)


class TestScenes(unittest.TestCase):
    def test_toutes_les_scenes(self):
        for nombre in (5, MAX_POPUPS):
            for S in SCENES:
                app = FausseApp(nombre)
                scene = S(app)
                for _ in range(int(scene.duree * 60) + 5):
                    scene.age += 1 / 60
                    scene.bouger(1 / 60)
                    self.assertLessEqual(len(app.popups), MAX_POPUPS)
                for p in app.popups:
                    self.assertTrue(math.isfinite(p.x) and math.isfinite(p.y), S.nom)
                    self.assertTrue(-600 < p.x < app.sw + 600, (S.nom, p.x))

    def test_stop_tient_dans_le_maximum(self):
        self.assertLessEqual(len(pixels("STOP")), MAX_POPUPS)

    def test_jeu_complet(self):
        app = FausseApp()
        jeu = Chasse(app)
        while app.popups:
            jeu.toucher(app.popups[0])
        jeu.bouger(0.01)                              # le boss arrive
        self.assertIsNotNone(jeu.boss)
        for _ in range(jeu.vie):
            jeu.toucher(jeu.boss)
        jeu.bouger(0.01)
        self.assertTrue(app.gagne)
        self.assertGreater(jeu.age, jeu.duree)        # la scène se termine
        self.assertEqual(app.detruites, MAX_POPUPS + 1)


class TestReste(unittest.TestCase):
    def test_on_ne_depasse_pas_le_maximum(self):
        with self.assertRaises(SystemExit):
            lire_options(["--max", "5000"])

    def test_quiz(self):
        for question, bonne, mauvaises, explication in QUESTIONS:
            self.assertNotIn(bonne, mauvaises)
            self.assertTrue(question and explication)

    def test_sons(self):
        for nom, (duree, onde) in SONS.items():
            self.assertEqual(len(fabriquer(duree, onde)), int(duree * 22050) * 2, nom)


if __name__ == "__main__":
    unittest.main()
