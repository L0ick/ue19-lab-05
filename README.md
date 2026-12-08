# ue19-lab-05 – Générateur de blagues

Petite application Python 3 qui interroge l'API publique
[Official Joke API](https://official-joke-api.appspot.com/random_joke)
avec la librairie [requests](https://docs.python-requests.org/en/latest/index.html)
et affiche une blague aléatoire dans le terminal.

## Fonctionnalités

- Envoie une requête HTTP GET à l'API (sans clé d'authentification).
- Affiche le type, le numéro, la question (`setup`) et la chute (`punchline`) de la blague.
- Gère les erreurs réseau et les codes HTTP d'erreur (timeout de 10 s).

Exemple de sortie :

```
[general] Blague n°42
Why did the scarecrow win an award?
-> Because he was outstanding in his field.
```

## Prérequis

- Python 3.8 ou plus récent **ou** Docker
- Un accès à Internet

## Installation et lancement (sans Docker)

```bash
git clone https://github.com/L0ick/ue19-lab-05.git
cd ue19-lab-05
python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Lancement avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Structure du projet

| Fichier            | Rôle                                         |
|--------------------|----------------------------------------------|
| `app.py`           | Programme qui interroge l'API                |
| `requirements.txt` | Dépendances Python (`requests`)              |
| `Dockerfile`       | Construction de l'image qui exécute `app.py` |
| `README.md`        | Ce fichier                                   |

## Auteur

L0ick – UE19, laboratoire 5
