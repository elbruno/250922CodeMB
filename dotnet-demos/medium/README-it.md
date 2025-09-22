# .NET C# Demo Intermedie - GitHub Copilot

*🌐 Lingue disponibili: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Questa cartella contiene esempi C# intermedi che dimostrano capacità più avanzate di GitHub Copilot.

## 🎯 Obiettivi di Apprendimento

- Usare Copilot per sviluppo Web API con ASP.NET Core
- Generare codice database Entity Framework
- Creare pattern di dependency injection
- Costruire middleware e gestione configurazione

## 📁 Progetti Demo

### 1. `WebApiDemo` - Web API ASP.NET Core
- **Competenze Copilot**: Controller, routing, middleware, swagger
- **Cosa Imparerai**: Costruire servizi RESTful con architettura appropriata

### 2. `DatabaseDemo` - Integrazione Entity Framework
- **Competenze Copilot**: DbContext, migration, query LINQ
- **Cosa Imparerai**: Operazioni database e pattern ORM

## 🚀 Come Eseguire

1. **Creare progetto Web API**:
   ```bash
   cd medium
   dotnet new webapi -n WebApiDemo
   dotnet sln ../CopilotDemos.sln add WebApiDemo/WebApiDemo.csproj
   ```

2. **Eseguire l'API**:
   ```bash
   cd WebApiDemo
   dotnet run
   ```

3. **Accedere a Swagger UI**: http://localhost:5000/swagger

## 💡 Consigli Avanzati Copilot

### Pattern Web API
```csharp
// TODO: Creare un controller con operazioni CRUD
// Includere codici di stato HTTP appropriati e modelli di risposta
// Aggiungere validazione input e gestione errori
```

### Integrazione Database
```csharp
// TODO: Creare modelli Entity Framework per un sistema blog
// Includere entità User, Post, e Comment con relazioni
```

## 📚 Prossimi Passi

Pronto per le [Demo di Livello Avanzato](../advanced/README.md)?