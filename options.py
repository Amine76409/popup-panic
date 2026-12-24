"""Les options qu'on peut écrire après le nom du programme."""

import argparse

from reglages import MAX_POPUPS


def nombre_popups(texte):
    nombre = int(texte)
    if not 5 <= nombre <= MAX_POPUPS:
        raise argparse.ArgumentTypeError(f"choisis un nombre entre 5 et {MAX_POPUPS}")
    return nombre


def lire_options(arguments=None):
    p = argparse.ArgumentParser(description="Popup Panic : une démo sans danger.")
    p.add_argument("--max", type=nombre_popups, default=MAX_POPUPS,
                   help=f"nombre de pop-up (5 à {MAX_POPUPS})")
    p.add_argument("--silence", action="store_true", help="sans bruitages")
    p.add_argument("--jeu", action="store_true", help="va directement au mini-jeu")
    return p.parse_args(arguments)
