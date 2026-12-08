"""
ue19-lab-05 - Affiche une blague aléatoire grâce à l'Official Joke API.
API utilisée : https://official-joke-api.appspot.com (gratuite, sans clé)
"""

import sys

import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"
TIMEOUT = 10  # secondes


def get_joke() -> dict:
    """Interroge l'API et renvoie la blague sous forme de dictionnaire."""
    response = requests.get(API_URL, timeout=TIMEOUT)
    response.raise_for_status()  # lève une exception si code HTTP 4xx/5xx
    return response.json()


def main() -> int:
    try:
        joke = get_joke()
    except requests.exceptions.RequestException as err:
        print(f"Erreur lors de l'appel à l'API : {err}", file=sys.stderr)
        return 1

    print(f"[{joke.get('type', 'general')}] Blague n°{joke.get('id')}")
    print(joke["setup"])
    print(f"-> {joke['punchline']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
