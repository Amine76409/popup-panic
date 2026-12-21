import tkinter as tk


class PopupApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()                 # fenêtre chef d'orchestre, cachée
        self.popups = []

        # --- Sortie de secours ---
        self.root.bind_all("<Escape>", lambda e: self.quit())

        self.make_popup()
        self.root.mainloop()

    # ---------- Sorties ----------
    def quit(self):
        self.root.destroy()

    # ---------- Les pop-up ----------
    def make_popup(self):
        win = tk.Toplevel(self.root)
        win.configure(bg="#120000")
        win.geometry("300x150")
        win.title("SYSTEM ALERT")

        frame = tk.Frame(win, bg="#ff1a1a", padx=2, pady=2)
        frame.pack(fill="both", expand=True)
        inner = tk.Frame(frame, bg="#120000")
        inner.pack(fill="both", expand=True)
        tk.Label(inner, text="SYSTEM ALERT", fg="#ff3b3b", bg="#120000",
                 font=("Consolas", 13, "bold")).pack(pady=(12, 4))
        tk.Label(inner, text="Unauthorized access detected...", fg="#ff9a9a", bg="#120000",
                 font=("Consolas", 10)).pack()

        win.protocol("WM_DELETE_WINDOW", self.quit)
        self.popups.append(win)


if __name__ == "__main__":
    PopupApp()
