FROM python:3.12-slim

WORKDIR /app

# Installer les dépendances d'abord (meilleure utilisation du cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Ne pas exécuter le conteneur en root
RUN useradd --create-home appuser
USER appuser

CMD ["python", "app.py"]
