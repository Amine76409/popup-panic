"""Le message de fin : ce qu'il faut retenir."""

import tkinter as tk

from quiz import Quiz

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


FOND, TEXTE, VERT, DOUX = "#0c1220", "#e8eef9", "#59ff8a", "#9fb0cf"


class Rapport:
    """La fenêtre de fin, calme et propre."""

    def __init__(self, app, duree):
        self.app = app
        self.win = tk.Toplevel(app.root)
        self.win.title("Fin de la démo")
        self.win.configure(bg=FOND, padx=34, pady=26)
        self.win.protocol("WM_DELETE_WINDOW", self.fermer)
        self.win.bind("<Escape>", lambda e: self.fermer())
        self.zone = tk.Frame(self.win, bg=FOND)
        self.zone.pack()
        self.accueil(duree)
        self.win.update_idletasks()
        x = (app.sw - self.win.winfo_reqwidth()) // 2
        y = (app.sh - self.win.winfo_reqheight()) // 3
        self.win.geometry(f"+{x}+{y}")
        self.win.focus_force()

    def vider(self):
        for w in self.zone.winfo_children():
            w.destroy()

    def ligne(self, texte, couleur=TEXTE, taille=11, gras=False, haut=0):
        police = ("Segoe UI", taille, "bold" if gras else "normal")
        tk.Label(self.zone, text=texte, bg=FOND, fg=couleur, font=police, justify="left",
                 wraplength=560).pack(anchor="w", pady=(haut, 2))

    def bouton(self, texte, action, couleur="#1f7a3d"):
        tk.Button(self.zone, text=texte, command=action, bg=couleur, fg="white", relief="flat",
                  font=("Segoe UI", 11, "bold"), padx=16, pady=7, wraplength=520,
                  justify="left").pack(anchor="w", pady=(8, 0))

    def accueil(self, duree):
        app = self.app
        self.ligne("C'était une démo. Ton PC va bien.", VERT, 18, True)
        self.ligne(f"{app.creees} pop-up ouvertes en {duree:.0f} secondes, jamais plus de {app.maximum} à la fois.", DOUX)
        if app.score:
            fin = "Boss battu, bravo !" if app.gagne else "Le boss court toujours..."
            self.ligne(f"Ton score : {app.score} points, {app.detruites} pop-up détruites. {fin}", "#ffd166", 12, True, 8)
        self.ligne("Ce qu'il faut retenir", TEXTE, 13, True, 16)
        self.ligne("Un simple fichier peut envahir ton écran. Un vrai virus, lui, ne te laisserait aucune sortie.", DOUX)
        for conseil in CONSEILS:
            self.ligne(f"•  {conseil[0].upper()}{conseil[1:]}.")
        self.bouton("Faire le quiz cyber (6 questions)", lambda: Quiz(self))
        self.bouton("Fermer", self.fermer, "#33415c")

    def fermer(self):
        self.app.root.destroy()
