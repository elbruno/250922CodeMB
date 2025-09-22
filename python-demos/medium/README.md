# Python Demos Intermedias - GitHub Copilot

*🌐 Idiomas disponibles: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Esta carpeta contiene ejemplos Python intermedios que demuestran capacidades más avanzadas de GitHub Copilot.

## 🎯 Objetivos de Aprendizaje

- Usar Copilot para integración de APIs y desarrollo web
- Generar código de procesamiento y análisis de datos
- Crear web scrapers y scripts de automatización
- Construir endpoints de API REST con Flask/FastAPI

## 📁 Archivos de Demo

### 1. `web_api_client.py` - Integración de API REST
- **Habilidades de Copilot**: Peticiones HTTP, manejo de JSON, gestión de errores
- **Lo que Aprenderás**: Generar código cliente de API y análisis de respuestas

### 2. `data_analysis.py` - Procesamiento de Datos con Pandas
- **Habilidades de Copilot**: Manipulación de datos, visualización, análisis estadístico
- **Lo que Aprenderás**: Trabajar con DataFrames y crear gráficos

### 3. `web_scraper.py` - Web Scraping
- **Habilidades de Copilot**: BeautifulSoup, requests, extracción de datos
- **Lo que Aprenderás**: Extraer datos estructurados de sitios web

### 4. `fastapi_server.py` - Servidor API REST
- **Habilidades de Copilot**: FastAPI, modelos Pydantic, endpoints async
- **Lo que Aprenderás**: Construir APIs web Python modernas

## 🚀 Cómo Ejecutar

1. **Instalar dependencias adicionales**:
   ```bash
   cd python-demos
   source venv/bin/activate
   pip install beautifulsoup4 lxml
   ```

2. **Ejecutar demos**:
   ```bash
   cd medium
   python web_api_client.py
   python data_analysis.py
   python web_scraper.py
   
   # Para el servidor API
   uvicorn fastapi_server:app --reload
   ```

## 💡 Consejos Avanzados de Copilot

### Patrones de Desarrollo de APIs
```python
# TODO: Crear un endpoint FastAPI que acepte datos de usuario
# y los valide usando modelos Pydantic
# Incluir manejo de errores adecuado y códigos de estado
```

### Flujos de Trabajo de Análisis de Datos
```python
# TODO: Cargar datos CSV, limpiar valores faltantes, y crear visualizaciones
# mostrando tendencias y correlaciones en el conjunto de datos
```

## 📚 Próximos Pasos

¿Listo para [Demos de Nivel Avanzado](../advanced/README.md)?