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
        win.geometry("300x150")
        win.title("SYSTEM ALERT")
        tk.Label(win, text="SYSTEM ALERT").pack(pady=(12, 4))
        tk.Label(win, text="Unauthorized access detected...").pack()

        win.protocol("WM_DELETE_WINDOW", self.quit)
        self.popups.append(win)


if __name__ == "__main__":
    PopupApp()
