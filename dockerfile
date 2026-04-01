# 1. Image de base Python
FROM python:3.11-slim

# 2. Dossier de travail dans le conteneur
WORKDIR /app

# 3. Copier les dépendances
COPY requirements.txt .

# 4. Installer les dépendances
RUN pip install -r requirements.txt

# 5. Copier tout le code
COPY . .

# 6. Exposer le port Flask
EXPOSE 5000

# 7. Lancer l'app
CMD ["python", "app.py"]
