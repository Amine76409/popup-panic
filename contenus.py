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


class Chargement(Contenu):
    """Une barre qui se remplit... et qui recule à 99 %."""

    def grand(self, toile, w, h, age):
        p = age * 0.16 % 1.25
        p = p if p < 0.99 else max(0.07, 0.99 - (p - 0.99) * 4)
        toile.create_text(w / 2, h * 0.25, text="Installation de 9 999 pop-up", fill=ROUGE, font=("Consolas", 10, "bold"))
        toile.create_rectangle(16, h * 0.45, w - 16, h * 0.65, outline=ROUGE)
        toile.create_rectangle(18, h * 0.45 + 2, 18 + (w - 36) * p, h * 0.65 - 2, fill=ROUGE, width=0)
        toile.create_text(w / 2, h * 0.83, text=f"{p * 100:.0f} %", fill=CLAIR, font=("Consolas", 10))


CONTENUS = [
    Contenu,
    Chargement,
]


def au_hasard():
    return random.choice(CONTENUS)()
