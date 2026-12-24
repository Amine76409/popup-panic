"""Tous les réglages de la démo, au même endroit."""

FPS = 60                 # images par seconde
DUREE_MAX = 240          # SÉCURITÉ : la démo s'arrête toute seule après ce temps (secondes)
MAX_POPUPS = 50          # SÉCURITÉ : jamais plus de pop-up que ça
SPAWN_MS = 350           # vitesse à laquelle le nombre double
GRANDE = (270, 130)      # taille normale d'une pop-up
PETITE = (104, 72)       # taille quand elles forment une figure
FLEE_DISTANCE = 260      # distance (pixels) à laquelle la pop-up fuit la souris
SECRET_CODE = "stop"     # mot de passe à taper pour tout fermer

TITLES = ["⚠ SYSTEM ALERT", "ACCESS DENIED", "VIRUS DETECTED", "WARNING.exe",
          "C:\\> HACKED", "ERROR 0xDEAD", "root@localhost", "DO NOT CLOSE"]
LINES = ["Unauthorized access detected...", "Encrypting files... 13%",
         "Your cursor is mine now.", "Tracking location...",
         "Connection established.", "lol tu peux pas me fermer",
         "Downloading more popups...", "Access to webcam... (non lol)"]
