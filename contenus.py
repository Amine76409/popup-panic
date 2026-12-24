"""Ce qu'il y a dans les pop-up. Chaque classe sait se dessiner."""

import random

from reglages import LINES, TITLES

CLAIR, ROUGE = "#ff9a9a", "#ff3b3b"


class Contenu:
    """La base : une fausse alerte. Trop petite, elle montre juste un symbole."""

    def __init__(self):
        self.titre, self.ligne = random.choice(TITLES), random.choice(LINES)
        self.debut = None

    def dessiner(self, toile, w, h, t):
        if self.debut is None:
            self.debut = t
        if w < 195 or h < 60:
            toile.create_text(w / 2, h / 2, text="⚠", fill=ROUGE, font=("Consolas", max(8, int(h * 0.5))))
        else:
            self.grand(toile, w, h, t - self.debut)

    def grand(self, toile, w, h, age):
        # Le titre clignote
        couleur = ROUGE if int(age * 3) % 2 else "white"
        toile.create_text(w / 2, h * 0.35, text=self.titre, fill=couleur, font=("Consolas", 13, "bold"))
        toile.create_text(w / 2, h * 0.68, text=self.ligne, fill=CLAIR, font=("Consolas", 9))


CONTENUS = [
    Contenu,
]


def au_hasard():
    return random.choice(CONTENUS)()
