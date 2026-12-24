"""Le quiz cyber : 6 questions pour voir si tu te ferais avoir."""

import random

# (question, bonne réponse, mauvaises réponses, explication)
QUESTIONS = [
    ("Tu reçois « facture.pdf.exe » par mail. C'est quoi ?",
     "Un programme déguisé en PDF", ["Un PDF normal", "Un PDF compressé"],
     "Seule la dernière extension compte : .exe est un programme. Windows cache souvent les extensions."),
    ("Une page web dit « Votre PC a 5 virus, appelez ce numéro ». Tu fais quoi ?",
     "Je ferme l'onglet, sans appeler", ["J'appelle vite", "Je clique sur Nettoyer"],
     "Une page web ne peut pas scanner ton PC. C'est l'arnaque au faux support technique."),
    ("Quel est le mot de passe le plus solide ?",
     "cheval-lampe-orage-citron-42", ["Azerty123!", "M0nCh4t"],
     "La longueur compte plus que les symboles. Un gestionnaire de mots de passe aide beaucoup."),
    ("Tu trouves une clé USB par terre. Tu fais quoi ?",
     "Je ne la branche pas", ["Je la branche pour trouver à qui elle est", "Je la branche, l'antivirus est là"],
     "Une clé piégée peut se faire passer pour un clavier et taper des commandes toute seule."),
    ("Un ami t'envoie un lien bizarre : « c'est toi sur la vidéo ??? »",
     "Je lui demande par un autre moyen", ["Je clique, c'est un ami", "Je me connecte pour voir"],
     "Son compte est peut-être piraté. On vérifie par téléphone ou en vrai."),
    ("Un rançongiciel a chiffré tes fichiers. Qu'est-ce qui te sauve le mieux ?",
     "Une sauvegarde débranchée du PC", ["Payer tout de suite", "Redémarrer plusieurs fois"],
     "Payer ne garantit rien. En France, cybermalveillance.gouv.fr aide les victimes."),
]


class Quiz:
    def __init__(self, rapport):
        self.r = rapport
        self.numero = self.bonnes = 0
        self.question()

    def question(self):
        texte, bonne, mauvaises, _ = QUESTIONS[self.numero]
        choix = [bonne, *mauvaises]
        random.shuffle(choix)
        self.r.vider()
        self.r.ligne(f"Question {self.numero + 1} sur {len(QUESTIONS)}", "#9fb0cf")
        self.r.ligne(texte, taille=14, gras=True, haut=4)
        for c in choix:
            self.r.bouton(c, lambda c=c: self.repondre(c), "#24324f")

    def repondre(self, choix):
        _, bonne, _, explication = QUESTIONS[self.numero]
        juste = choix == bonne
        self.bonnes += juste
        self.numero += 1
        self.r.vider()
        self.r.ligne("Bien vu !" if juste else "Aïe, piégé...", "#59ff8a" if juste else "#ff6b6b", 18, True)
        self.r.ligne(f"La bonne réponse : {bonne}", gras=True, haut=6)
        self.r.ligne(explication, "#9fb0cf", haut=4)
        self.r.bouton("Suite", self.question if self.numero < len(QUESTIONS) else self.fin)

    def fin(self):
        total = len(QUESTIONS)
        rang = ("Expert cyber" if self.bonnes == total else "Bon réflexe" if self.bonnes >= total / 2
                else "Cible facile... relis les explications !")
        self.r.vider()
        self.r.ligne(f"{self.bonnes} / {total}", "#59ff8a", 26, True)
        self.r.ligne(rang, taille=14, gras=True)
        self.r.bouton("Fermer", self.r.fermer, "#33415c")
