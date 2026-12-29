# 🤖 Jeu de programmation pour enfants de 8 à 12 ans

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Interface-Tkinter-00CED1)
![Linux](https://img.shields.io/badge/Exécutable-Linux-FCC624?logo=linux&logoColor=black)

### [⬇️ Télécharger le jeu](https://github.com/MedUseer/Dev2Projet-2026-2027/releases/latest)


*Projet du cours de Développement II*


---

##  Fonctionnalités

| | |
|---|---|
| **Blocs à glisser-déposer** | Avancer, tourner, collecter, répéter, si/sinon |
| ▶️ **Deux modes d’exécution** | Complet ou pas à pas |
| **Défi** | Nombre d’instructions limité par niveau |
| ⭐ **Score** | De 1 à 3 étoiles, meilleur résultat conservé par joueur |
| 🛠️ **Création de niveaux** | Grille de 5×5 à 10×10, murs, gemmes, départ et arrivée |

---

##  Technologies utilisées

| Technologie | Rôle |
|---|---|
| **Python** | Langage principal |
| **Tkinter** | Interface graphique |
| **Pillow** | Chargement et affichage des images du robot |
| **Emoji** | Affichage des emojis dans le jeu |

---

## 🎮 Élèves : jouer (Linux)

Aucune installation de Python n’est nécessaire.

1. Télécharger **`robot-game-linux.tar.gz`** depuis la [dernière release](https://github.com/MedUseer/Dev2Projet-2026-2027/releases/latest).
2. Extraire l’archive et ouvrir un terminal dans le dossier obtenu.
3. Lancer le jeu une première fois, puis le fermer : le dossier `data/` est créé.

```bash
./robot-game
```

4. Copier le fichier **`level_record.json` reçu de la formatrice** dans `data/` (remplacer l’existant).
5. Relancer le jeu et jouer.

> ATTENTION
> Les niveaux **ne sont pas inclus** dans l’exécutable. Sans le `level_record.json` de la formatrice, la liste des niveaux reste vide.

---

## 👩‍🏫 Formatrice : créer les niveaux

1. Dans la [dernière release](https://github.com/MedUseer/Dev2Projet-2026-2027/releases/latest), télécharger **`createur-niveaux.zip`** et l’extraire.
2. Installer Python 3.10+ (Debian/Ubuntu : `sudo apt install python3-tk python3-venv`).
3. Dans le dossier extrait :

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
cd src
python3 main.py
```

4. Répondre aux questions dans le terminal (titre, dimensions, positions, instructions, gemmes, murs).
5. Réussir le niveau dans la fenêtre : la solution la plus courte sert de référence pour les étoiles.
6. Cliquer sur **« enregistrer le niveau »**.
7. Partager le fichier **`src/data/level_record.json`** avec les élèves.

---

## ⭐ Calcul des étoiles

| Instructions utilisées | Étoiles |
|---|:---:|
| Autant ou moins que la référence | ⭐⭐⭐ |
| 1 ou 2 de plus | ⭐⭐ |
| 3 de plus ou davantage | ⭐ |

---


## 👥 Équipe

**Mehdi Ennaciri · Maxime Bauduin · Robin Chaumont · Hongkun Yu**
