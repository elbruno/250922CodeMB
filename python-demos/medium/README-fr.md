# Démos Python Intermédiaires - GitHub Copilot

*🌐 Langues disponibles : [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Ce dossier contient des exemples Python intermédiaires démontrant des capacités plus avancées de GitHub Copilot.

## 🎯 Objectifs d'Apprentissage

- Utiliser Copilot pour l'intégration d'API et développement web
- Générer du code de traitement et d'analyse de données
- Créer des web scrapers et scripts d'automatisation
- Construire des endpoints d'API REST avec Flask/FastAPI

## 📁 Fichiers de Démo

### 1. `web_api_client.py` - Intégration d'API REST
- **Compétences Copilot** : Requêtes HTTP, gestion JSON, gestion d'erreurs
- **Ce que Vous Apprendrez** : Générer du code client API et analyse de réponses

### 2. `data_analysis.py` - Traitement de Données avec Pandas
- **Compétences Copilot** : Manipulation de données, visualisation, analyse statistique
- **Ce que Vous Apprendrez** : Travailler avec les DataFrames et créer des graphiques

### 3. `web_scraper.py` - Web Scraping
- **Compétences Copilot** : BeautifulSoup, requests, extraction de données
- **Ce que Vous Apprendrez** : Extraire des données structurées de sites web

### 4. `fastapi_server.py` - Serveur API REST
- **Compétences Copilot** : FastAPI, modèles Pydantic, endpoints async
- **Ce que Vous Apprendrez** : Construire des APIs web Python modernes

## 🚀 Comment Exécuter

1. **Installer les dépendances supplémentaires** :
   ```bash
   cd python-demos
   source venv/bin/activate
   pip install beautifulsoup4 lxml
   ```

2. **Exécuter les démos** :
   ```bash
   cd medium
   python web_api_client.py
   python data_analysis.py
   python web_scraper.py
   
   # Pour le serveur API
   uvicorn fastapi_server:app --reload
   ```

## 💡 Conseils Avancés Copilot

### Patterns de Développement d'API
```python
# TODO: Créer un endpoint FastAPI qui accepte des données utilisateur
# et les valide en utilisant des modèles Pydantic
# Inclure la gestion d'erreurs appropriée et les codes de statut
```

### Flux de Travail d'Analyse de Données
```python
# TODO: Charger des données CSV, nettoyer les valeurs manquantes, et créer des visualisations
# montrant les tendances et corrélations dans le jeu de données
```

## 📚 Prochaines Étapes

Prêt pour les [Démos de Niveau Avancé](../advanced/README.md) ?