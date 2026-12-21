"""
Popup Panic — démonstration pédagogique (initiation aux dangers d'internet).

But : montrer, de façon spectaculaire mais SANS DANGER, ce que fait un
fichier piégé qui ouvre plein de pop-up :
  - les pop-up doublent à chaque ouverture et remplissent vite l'écran,
  - elles fuient la souris,
  - de fausses alertes "VIRUS DETECTED" s'affichent.

Pourquoi c'est une démo responsable (et pas un vrai malware) :
  >>> il y a un nombre MAXIMUM de pop-up (MAX_POPUPS) : le PC ne gèle jamais.
  >>> il y a toujours une sortie : le mot de passe "stop".

Sortie :
  - tape le mot de passe "stop" (partout si la librairie keyboard est installée,
    sinon quand une fenêtre du programme est active) ;
  - Échap reste en secours UNIQUEMENT si keyboard n'est pas installé.

Pour taper "stop" depuis n'importe où :  pip install keyboard

Lancer :  python popup_panic.py

Projet perso / portfolio cyber — démonstration d'automatisation d'interface.
"""

import random
import tkinter as tk

# La librairie keyboard écoute le clavier au niveau du système entier.
# (C'est la même technique qu'un keylogger : ici on s'en sert seulement
#  pour détecter le mot de passe de sortie.)
try:
    import keyboard
    HAS_KEYBOARD = True
except ImportError:
    HAS_KEYBOARD = False

# ---------------- Réglages ----------------
MAX_POPUPS = 50          # SÉCURITÉ : jamais plus de pop-up que ça
SPAWN_MS = 350           # vitesse à laquelle le nombre double
FLEE_DISTANCE = 70       # distance (pixels) à laquelle la pop-up fuit la souris
SECRET_CODE = "stop"     # mot de passe à taper pour tout fermer

TITLES = ["⚠ SYSTEM ALERT", "ACCESS DENIED", "VIRUS DETECTED", "WARNING.exe",
          "C:\\> HACKED", "ERROR 0xDEAD", "root@localhost", "DO NOT CLOSE"]
LINES = ["Unauthorized access detected...", "Encrypting files... 13%",
         "Your cursor is mine now.", "Tracking location...",
         "Connection established.", "lol tu peux pas me fermer",
         "Downloading more popups...", "Access to webcam... (non lol)"]


class PopupApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()                 # fenêtre chef d'orchestre, cachée
        self.popups = []
        self.typed = ""
        self.global_typed = ""

        # --- Sorties de secours ---
        self.root.bind_all("<Key>", self.on_key)        # mot de passe (fenêtre active)
        if HAS_KEYBOARD:
            keyboard.on_press(self.on_global_key)        # mot de passe partout
            print(f"[INFO] tape '{SECRET_CODE}' n'importe où pour arrêter.")
        else:
            # Pas de keyboard : on garde Échap en secours pour ne jamais rester bloqué
            self.root.bind_all("<Escape>", lambda e: self.quit())
            print(f"[INFO] tape '{SECRET_CODE}' (fenêtre active) ou Échap pour arrêter.")

        self.sw = self.root.winfo_screenwidth()
        self.sh = self.root.winfo_screenheight()

        print("[DEMO] Popup Panic lancé — ceci est une démonstration sans danger.")
        self.spawn()
        self.root.mainloop()

    # ---------- Sorties ----------
    def on_key(self, event):
        self.typed = (self.typed + event.char)[-len(SECRET_CODE):]
        if self.typed.lower() == SECRET_CODE:
            self.quit()

    def on_global_key(self, event):
        """Tourne dans un autre thread : on renvoie l'arrêt vers tkinter avec after()."""
        name = getattr(event, "name", "") or ""
        if len(name) == 1:
            self.global_typed = (self.global_typed + name)[-len(SECRET_CODE):]
            if self.global_typed.lower() == SECRET_CODE:
                self.root.after(0, self.quit)

    def quit(self):
        if HAS_KEYBOARD:
            keyboard.unhook_all()
        # Message pédagogique de fin
        print("\n" + "=" * 55)
        print("  FIN DE LA DÉMO — ce que tu viens de voir :")
        print("  - un simple fichier .py peut envahir ton écran ;")
        print("  - un VRAI malware, lui, ne te laisserait AUCUNE sortie.")
        print("  Comment se protéger :")
        print("  - n'exécute jamais un fichier dont tu ne connais pas la source ;")
        print("  - méfie-toi des .exe/.py reçus par mail ou téléchargés ;")
        print("  - garde un antivirus et des sauvegardes à jour.")
        print("=" * 55)
        self.root.destroy()

    # ---------- Les pop-up ----------
    def spawn(self):
        """Double le nombre de pop-up à chaque tour, jusqu'au maximum."""
        current = len(self.popups)
        target = min(MAX_POPUPS, max(1, current * 2))    # 1, 2, 4, 8, 16... plafonné
        for _ in range(target - current):
            self.make_popup()
        if current < MAX_POPUPS:
            self.root.after(SPAWN_MS, self.spawn)         # on continue tant qu'on peut

    def make_popup(self):
        if len(self.popups) >= MAX_POPUPS:
            return
        win = tk.Toplevel(self.root)
        win.configure(bg="#120000")
        win.attributes("-topmost", True)

        w, h = 300, 150
        x = random.randint(0, max(self.sw - w, 1))
        y = random.randint(0, max(self.sh - h, 1))
        win.geometry(f"{w}x{h}+{x}+{y}")
        win.title(random.choice(TITLES))

        frame = tk.Frame(win, bg="#ff1a1a", padx=2, pady=2)
        frame.pack(fill="both", expand=True)
        inner = tk.Frame(frame, bg="#120000")
        inner.pack(fill="both", expand=True)
        tk.Label(inner, text=random.choice(TITLES), fg="#ff3b3b", bg="#120000",
                 font=("Consolas", 13, "bold")).pack(pady=(12, 4))
        tk.Label(inner, text=random.choice(LINES), fg="#ff9a9a", bg="#120000",
                 font=("Consolas", 10)).pack()
        tk.Button(inner, text="OK", bg="#ff1a1a", fg="white", relief="flat",
                  width=10, command=lambda: self.close_one(win)).pack(pady=10)

        # Fermer avec la croix en rouvre une autre (dans la limite du maximum)
        win.protocol("WM_DELETE_WINDOW", lambda: self.close_one(win, reopen=True))
        win.bind("<Motion>", lambda e, wd=win: self.flee(e, wd))
        self.popups.append(win)

    def flee(self, event, win):
        cx = win.winfo_rootx() + win.winfo_width() / 2
        cy = win.winfo_rooty() + win.winfo_height() / 2
        if abs(event.x_root - cx) < FLEE_DISTANCE and abs(event.y_root - cy) < FLEE_DISTANCE:
            x = random.randint(0, max(self.sw - win.winfo_width(), 1))
            y = random.randint(0, max(self.sh - win.winfo_height(), 1))
            win.geometry(f"+{x}+{y}")

    def close_one(self, win, reopen=False):
        if win in self.popups:
            self.popups.remove(win)
        win.destroy()
        if reopen and len(self.popups) < MAX_POPUPS:
            self.make_popup()


if __name__ == "__main__":
    PopupApp()
