"""Le message de fin : ce qu'il faut retenir."""

CONSEILS = [
    "n'exécute jamais un fichier dont tu ne connais pas la source",
    "méfie-toi des .exe et .py reçus par mail ou téléchargés",
    "garde un antivirus et des sauvegardes à jour",
]


def afficher_console():
    print("\n" + "=" * 62)
    print("  FIN DE LA DÉMO — ce que tu viens de voir :")
    print("  - un simple fichier .py peut envahir ton écran ;")
    print("  - un VRAI malware, lui, ne te laisserait AUCUNE sortie.")
    print("  Comment se protéger :")
    for conseil in CONSEILS:
        print(f"  - {conseil} ;")
    print("=" * 62)
