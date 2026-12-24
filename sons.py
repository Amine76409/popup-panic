"""Les bruitages, fabriqués par calcul (Windows seulement)."""

import math
import random
import struct
import tempfile
import wave
from pathlib import Path

try:
    import winsound
except ImportError:
    winsound = None

HZ = 22050


def fabriquer(duree, onde):
    """onde(t) renvoie une valeur entre -1 et 1."""
    valeurs = [max(-1, min(1, onde(i / HZ))) for i in range(int(duree * HZ))]
    return struct.pack(f"<{len(valeurs)}h", *(int(v * 14000) for v in valeurs))


SONS = {
    "pop": (0.09, lambda t: math.sin(2 * math.pi * (900 - 5000 * t) * t) * math.exp(-t * 40)),
    "touche": (0.14, lambda t: math.sin(2 * math.pi * (300 + 4000 * t) * t) * math.exp(-t * 18)),
    "boum": (0.9, lambda t: (random.uniform(-1, 1) * 0.7 + math.sin(2 * math.pi * 55 * t)) * math.exp(-t * 5)),
    "scene": (0.35, lambda t: math.sin(2 * math.pi * (180 + 900 * t) * t) * 0.5 * math.exp(-t * 6)),
    "gagne": (0.8, lambda t: math.sin(2 * math.pi * [523, 659, 784, 1047][min(3, int(t / 0.13))] * t) * 0.6 * math.exp(-t * 2)),
}


class Sons:
    def __init__(self, actif=True):
        self.fichiers = {}
        if not actif or winsound is None:
            return
        for nom, (duree, onde) in SONS.items():
            fichier = Path(tempfile.gettempdir()) / f"popup_panic_{nom}.wav"
            with wave.open(str(fichier), "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(HZ)
                f.writeframes(fabriquer(duree, onde))
            self.fichiers[nom] = str(fichier)

    def jouer(self, nom):
        if nom in self.fichiers:
            winsound.PlaySound(self.fichiers[nom], winsound.SND_ASYNC | winsound.SND_FILENAME)
