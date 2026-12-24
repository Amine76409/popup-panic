"""Ce qu'il y a dans les pop-up. Chaque classe sait se dessiner."""

import math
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


class Terminal(Contenu):
    """Un faux terminal. Tout est inventé : rien n'est lu sur le PC."""
    LIGNES = ["> connexion au frigo... OK", "> vol des cookies (au chocolat)", "> scan: devoirs_finis.txt",
              "  fichier introuvable", "> pirater(la_lune)", "  erreur: trop loin", "> chat.exe a mangé la souris",
              "> accès refusé, accès accordé,", "  accès... on sait plus", "> ping maman : 1 ms"]

    def grand(self, toile, w, h, age):
        lettres = int(age * 28) % 900
        texte = "\n".join(self.LIGNES)
        texte = (texte + "\n" + texte + "\n" + texte)[: 60 + lettres]
        visibles = texte.split("\n")[-max(1, int(h / 15)):]
        curseur = "█" if int(age * 3) % 2 else ""
        toile.create_text(8, 4, anchor="nw", text="\n".join(visibles) + curseur, fill="#59ff8a", font=("Consolas", 9))


class Radar(Contenu):
    """Un radar qui cherche... la souris."""

    def __init__(self):
        super().__init__()
        self.points = [(random.random(), random.uniform(0.2, 0.95)) for _ in range(5)]

    def grand(self, toile, w, h, age):
        cx, cy, r = h * 0.55, h / 2, h * 0.42
        for k in (1, 0.66, 0.33):
            toile.create_oval(cx - r * k, cy - r * k, cx + r * k, cy + r * k, outline="#5c1010")
        angle = age * 120 % 360
        toile.create_arc(cx - r, cy - r, cx + r, cy + r, start=-angle, extent=45, fill="#7a1414", outline="")
        for a, d in self.points:
            depuis = (angle - a * 360) % 360
            if depuis < 200:                       # le point brille quand le radar passe
                x, y = cx + math.cos(a * 2 * math.pi) * d * r, cy + math.sin(a * 2 * math.pi) * d * r
                taille = 4 * (1 - depuis / 200) + 1
                toile.create_oval(x - taille, y - taille, x + taille, y + taille, fill=ROUGE, width=0)
        toile.create_text(w * 0.72, h * 0.4, text="SOURIS\nREPÉRÉE", fill=ROUGE, justify="center",
                          font=("Consolas", 11, "bold"))
        toile.create_text(w * 0.72, h * 0.75, text=f"{random.randint(1, 999)} px", fill=CLAIR, font=("Consolas", 9))


class Compte(Contenu):
    """Un compte à rebours qui finit en BOUH."""

    def grand(self, toile, w, h, age):
        reste = 10 - age % 13
        if reste < 0:
            fond = ROUGE if int(age * 8) % 2 else "#120000"
            toile.create_rectangle(0, 0, w, h, fill=fond, width=0)
            toile.create_text(w / 2, h / 2, text="BOUH !", fill="white", font=("Consolas", 26, "bold"))
        else:
            toile.create_text(w / 2, h * 0.2, text="Cette fenêtre va faire peur dans", fill=CLAIR, font=("Consolas", 9))
            toile.create_text(w / 2, h * 0.6, text=f"{reste:04.1f}", fill=ROUGE, font=("Consolas", 30, "bold"))


class Boss(Contenu):
    """La mère de toutes les pop-up. Elle a une barre de vie."""

    def __init__(self, scene):
        super().__init__()
        self.scene = scene
        self.depart = scene.vie

    def dessiner(self, toile, w, h, t):
        vie = self.scene.vie / self.depart
        toile.create_rectangle(10, 8, w - 10, 20, outline=ROUGE)
        toile.create_rectangle(10, 8, 10 + (w - 20) * vie, 20, fill="#59ff8a" if vie > 0.4 else ROUGE, width=0)
        # Deux yeux et une bouche qui tremble quand elle a mal
        e, tremble = min(w, h) / 9, (1 - vie) * 5 * math.sin(t * 40)
        for cote in (-1, 1):
            x, y = w / 2 + cote * e * 2.2 + tremble, h * 0.42
            toile.create_oval(x - e, y - e, x + e, y + e, fill="white", width=0)
            toile.create_oval(x - e / 2, y - e / 2, x + e / 2, y + e / 2, fill="black", width=0)
            toile.create_line(x - e, y - e * (1.6 + 0.6 * cote), x + e, y - e * (1.6 - 0.6 * cote), fill=ROUGE, width=5)
        points = [(w / 2 + (k - 4) * e * 0.8, h * 0.78 + (e * 0.4 if k % 2 else -e * 0.4)) for k in range(9)]
        toile.create_line(*[v for p in points for v in p], fill=ROUGE, width=4)


CONTENUS = [
    Contenu,
    Chargement,
    Terminal,
    Radar,
    Compte,
]


def au_hasard():
    return random.choice(CONTENUS)()
