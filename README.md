# Popup Panic 🚨

50 fenêtres prennent vie : elles t'envahissent, forment un cœur, une sphère 3D, un serpent... puis **c'est à toi de les détruire**, et de battre le boss.

> **Projet perso / portfolio cyber.** Une démo **responsable** sur les dangers des fichiers inconnus. Rien n'est lu, rien n'est envoyé, tous les messages sont inventés.

## Lancer

Double-clique sur **`lancer_popup_panic.bat`**, ou :

```bash
python -m pip install -r requirements.txt
python popup_panic.py
```

| Option | Effet |
|---|---|
| `--jeu` | va directement au mini-jeu |
| `--max 20` | moins de pop-up (5 à 50) |
| `--silence` | sans bruitages |

## Arrêter

- Tape **`stop`** (partout si `keyboard` est installé, sinon dans une fenêtre de la démo).
- Ou clique sur **TOUT ARRÊTER** dans le petit panneau vert, toujours visible en bas à gauche.
- Sans rien faire, la démo s'arrête toute seule après 4 minutes.
- **Échap** marche aussi si `keyboard` n'est pas installé.

## Le spectacle

Invasion, rebonds, portail, vague, cœur, galaxie, sphère 3D, ADN, serpent, avalanche, **S.T.O.P**, explosion, puis le jeu. **Espace** passe à la scène suivante. La souris agit pendant l'invasion, le serpent et l'avalanche.

À la fin : un rapport avec les chiffres de la démo, et un **quiz cyber** de 6 questions.

## Le point cyber (à expliquer en entretien)

- Un vrai malware ne laisserait **aucune** sortie et **aucune** limite : c'est la différence entre une démo et une attaque.
- La librairie `keyboard` écoute tout le clavier : même technique qu'un **keylogger**. Ici, on garde seulement les 4 dernières lettres, en mémoire. L'outil est neutre, c'est l'intention qui change tout.
- Le maximum est vérifié à **un seul endroit** (`PopupApp.ajouter`) : impossible de l'oublier ailleurs.

## Comment ça marche

- Chaque pop-up a une position et une vitesse, comme une balle (`popup.py`).
- Une figure, c'est une fonction qui dit *où va la fenêtre numéro i* (`scenes/figures.py`). Un ressort l'attire vers sa place.
- La sphère et l'ADN sont en vraie 3D : plus une fenêtre est loin, plus elle est petite (`scenes/volumes.py`).
- Les bruitages sont calculés, il n'y a aucun fichier son (`sons.py`).

Les tests : `python -m unittest`
