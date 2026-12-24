"""La sortie de secours : le mot de passe marche toujours."""

# La librairie keyboard écoute le clavier au niveau du système entier.
# (C'est la même technique qu'un keylogger : ici on garde seulement les
#  4 dernières lettres, pour reconnaître le mot de passe.)
try:
    import keyboard
except ImportError:
    keyboard = None

from reglages import SECRET_CODE


class Sortie:
    def __init__(self, root):
        self.demandee = False          # True = il faut tout fermer
        self.tape = {"fenetre": "", "partout": ""}
        root.bind_all("<Key>", lambda e: self.lettre("fenetre", e.char))
        if keyboard:
            keyboard.on_press(self.touche_partout)
            print(f"[INFO] tape '{SECRET_CODE}' n'importe où pour arrêter.")
        else:
            # Pas de keyboard : on garde Échap en secours pour ne jamais rester bloqué
            root.bind_all("<Escape>", lambda e: self.demander())
            print(f"[INFO] tape '{SECRET_CODE}' (fenêtre active) ou Échap pour arrêter.")

    def demander(self):
        self.demandee = True

    def lettre(self, source, caractere):
        self.tape[source] = (self.tape[source] + caractere)[-len(SECRET_CODE):]
        if self.tape[source].lower() == SECRET_CODE:
            self.demander()

    def touche_partout(self, event):
        """Tourne dans un autre thread : on lève juste un drapeau, sans toucher à tkinter."""
        nom = getattr(event, "name", "") or ""
        if len(nom) == 1:
            self.lettre("partout", nom)

    def arreter(self):
        if keyboard:
            keyboard.unhook_all()
