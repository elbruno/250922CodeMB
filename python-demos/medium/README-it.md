# Demo Python Intermedie - GitHub Copilot

*🌐 Lingue disponibili: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Questa cartella contiene esempi Python intermedi che dimostrano capacità più avanzate di GitHub Copilot.

## 🎯 Obiettivi di Apprendimento

- Usare Copilot per integrazione API e sviluppo web
- Generare codice di elaborazione e analisi dati
- Creare web scraper e script di automazione
- Costruire endpoint API REST con Flask/FastAPI

## 📁 File Demo

### 1. `web_api_client.py` - Integrazione API REST
- **Competenze Copilot**: Richieste HTTP, gestione JSON, gestione errori
- **Cosa Imparerai**: Generare codice client API e analisi risposte

### 2. `data_analysis.py` - Elaborazione Dati con Pandas
- **Competenze Copilot**: Manipolazione dati, visualizzazione, analisi statistica
- **Cosa Imparerai**: Lavorare con DataFrame e creare grafici

### 3. `web_scraper.py` - Web Scraping
- **Competenze Copilot**: BeautifulSoup, requests, estrazione dati
- **Cosa Imparerai**: Estrarre dati strutturati da siti web

### 4. `fastapi_server.py` - Server API REST
- **Competenze Copilot**: FastAPI, modelli Pydantic, endpoint async
- **Cosa Imparerai**: Costruire API web Python moderne

## 🚀 Come Eseguire

1. **Installare dipendenze aggiuntive**:
   ```bash
   cd python-demos
   source venv/bin/activate
   pip install beautifulsoup4 lxml
   ```

2. **Eseguire demo**:
   ```bash
   cd medium
   python web_api_client.py
   python data_analysis.py
   python web_scraper.py
   
   # Per il server API
   uvicorn fastapi_server:app --reload
   ```

## 💡 Consigli Avanzati Copilot

### Pattern di Sviluppo API
```python
# TODO: Creare un endpoint FastAPI che accetta dati utente
# e li valida usando modelli Pydantic
# Includere gestione errori appropriata e codici di stato
```

### Flussi di Lavoro Analisi Dati
```python
# TODO: Caricare dati CSV, pulire valori mancanti, e creare visualizzazioni
# mostrando tendenze e correlazioni nel dataset
```

## 📚 Prossimi Passi

Pronto per le [Demo di Livello Avanzato](../advanced/README.md)?