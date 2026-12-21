# Popup Panic 🚨 — démo "danger des fichiers"

Démonstration pédagogique (initiation aux dangers d'internet) : comment un simple fichier `.py` peut envahir ton écran de pop-up.

> **Projet perso / portfolio cyber.** C'est une démo **responsable** : il y a un nombre maximum de pop-up, donc le PC ne gèle jamais, et il y a toujours une sortie.

## Ce que ça fait

- Les pop-up rouges façon "alerte virus" **doublent à chaque fois** (1, 2, 4, 8…) jusqu'à un maximum.
- Elles fuient la souris et se rouvrent quand on clique sur la croix.
- À l'arrêt, un **message pédagogique** explique comment se protéger.

## Sortie

- Tape le mot de passe **`stop`** (partout si `keyboard` est installé, sinon fenêtre active).
- **Échap** reste en secours **uniquement** si `keyboard` n'est pas installé.

Pour taper `stop` depuis n'importe où :
```bash
pip install keyboard
```

## Lancer

```bash
python popup_panic.py
```

## Le point cyber (à expliquer en entretien)

- Un vrai malware ne laisserait **aucune** sortie et **aucune** limite : c'est la différence entre une démo et une attaque.
- La librairie `keyboard` écoute tout le clavier : même technique qu'un **keylogger**. L'outil est neutre, c'est l'intention qui change tout.
- Protection : ne jamais exécuter un fichier de source inconnue, se méfier des pièces jointes, antivirus + sauvegardes à jour.
