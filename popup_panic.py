import random
import tkinter as tk

# ---------------- Réglages ----------------
MAX_POPUPS = 50          # SÉCURITÉ : jamais plus de pop-up que ça
SPAWN_MS = 350           # vitesse à laquelle le nombre double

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

        # --- Sortie de secours ---
        self.root.bind_all("<Escape>", lambda e: self.quit())

        self.sw = self.root.winfo_screenwidth()
        self.sh = self.root.winfo_screenheight()

        self.spawn()
        self.root.mainloop()

    # ---------- Sorties ----------
    def quit(self):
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

        win.protocol("WM_DELETE_WINDOW", self.quit)
        self.popups.append(win)


if __name__ == "__main__":
    PopupApp()
