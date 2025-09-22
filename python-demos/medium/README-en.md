# Python Medium Demos - GitHub Copilot

*🌐 Available languages: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

This folder contains intermediate Python examples demonstrating more advanced GitHub Copilot capabilities.

## 🎯 Learning Objectives

- Use Copilot for API integration and web development
- Generate data processing and analysis code
- Create web scrapers and automation scripts
- Build REST API endpoints with Flask/FastAPI

## 📁 Demo Files

### 1. `web_api_client.py` - REST API Integration
- **Copilot Skills**: HTTP requests, JSON handling, error handling
- **What You'll Learn**: Generating API client code and response parsing

### 2. `data_analysis.py` - Data Processing with Pandas
- **Copilot Skills**: Data manipulation, visualization, statistical analysis
- **What You'll Learn**: Working with DataFrames and creating charts

### 3. `web_scraper.py` - Web Scraping
- **Copilot Skills**: BeautifulSoup, requests, data extraction
- **What You'll Learn**: Extracting structured data from websites

### 4. `fastapi_server.py` - REST API Server
- **Copilot Skills**: FastAPI, Pydantic models, async endpoints
- **What You'll Learn**: Building modern Python web APIs

## 🚀 How to Run

1. **Install additional dependencies**:
   ```bash
   cd python-demos
   source venv/bin/activate
   pip install beautifulsoup4 lxml
   ```

2. **Run demos**:
   ```bash
   cd medium
   python web_api_client.py
   python data_analysis.py
   python web_scraper.py
   
   # For the API server
   uvicorn fastapi_server:app --reload
   ```

## 💡 Advanced Copilot Tips

### API Development Patterns
```python
# TODO: Create a FastAPI endpoint that accepts user data
# and validates it using Pydantic models
# Include proper error handling and status codes
```

### Data Analysis Workflows
```python
# TODO: Load CSV data, clean missing values, and create visualizations
# showing trends and correlations in the dataset
```

## 📚 Next Steps

Ready for [Advanced Level Demos](../advanced/README.md)?