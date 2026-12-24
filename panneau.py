"""Le petit panneau toujours visible : on sait toujours comment sortir."""

import tkinter as tk

from reglages import SECRET_CODE


class Panneau:
    def __init__(self, app):
        self.app = app
        self.win = tk.Toplevel(app.root)
        self.win.title("Popup Panic — démo")
        self.win.attributes("-topmost", True)
        self.win.resizable(False, False)
        self.win.configure(bg="#0c1a10", padx=14, pady=8)
        self.texte = tk.Label(self.win, bg="#0c1a10", fg="#8dffb0", font=("Consolas", 10), justify="left")
        self.texte.pack(anchor="w")
        tk.Button(self.win, text="TOUT ARRÊTER", command=app.sortie.demander, bg="#1f7a3d", fg="white",
                  relief="flat", font=("Consolas", 10, "bold")).pack(fill="x", pady=(6, 0))
        self.win.protocol("WM_DELETE_WINDOW", app.sortie.demander)      # ici, la croix marche vraiment
        self.win.geometry("+12-60")
        self.ecrire("")
        self.win.focus_force()

    def ecrire(self, info):
        self.texte.configure(text=f"Démo sans danger.\nPour arrêter : tape {SECRET_CODE}\n{info}")

    def au_dessus(self):
        """Repasse devant les pop-up."""
        self.win.lift()
