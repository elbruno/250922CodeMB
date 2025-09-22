# .NET C# Démos Intermédiaires - GitHub Copilot

*🌐 Langues disponibles : [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Ce dossier contient des exemples C# intermédiaires démontrant des capacités plus avancées de GitHub Copilot.

## 🎯 Objectifs d'Apprentissage

- Utiliser Copilot pour le développement d'API Web avec ASP.NET Core
- Générer du code de base de données Entity Framework
- Créer des patterns d'injection de dépendances
- Construire du middleware et gestion de configuration

## 📁 Projets Démo

### 1. `WebApiDemo` - API Web ASP.NET Core
- **Compétences Copilot** : Contrôleurs, routage, middleware, swagger
- **Ce que Vous Apprendrez** : Construire des services RESTful avec architecture appropriée

### 2. `DatabaseDemo` - Intégration Entity Framework
- **Compétences Copilot** : DbContext, migrations, requêtes LINQ
- **Ce que Vous Apprendrez** : Opérations de base de données et patterns ORM

## 🚀 Comment Exécuter

1. **Créer le projet API Web** :
   ```bash
   cd medium
   dotnet new webapi -n WebApiDemo
   dotnet sln ../CopilotDemos.sln add WebApiDemo/WebApiDemo.csproj
   ```

2. **Exécuter l'API** :
   ```bash
   cd WebApiDemo
   dotnet run
   ```

3. **Accéder à Swagger UI** : http://localhost:5000/swagger

## 💡 Conseils Avancés Copilot

### Patterns d'API Web
```csharp
// TODO: Créer un contrôleur avec opérations CRUD
// Inclure les codes de statut HTTP appropriés et modèles de réponse
// Ajouter validation d'entrée et gestion d'erreurs
```

### Intégration Base de Données
```csharp
// TODO: Créer des modèles Entity Framework pour un système de blog
// Inclure les entités User, Post, et Comment avec relations
```

## 📚 Prochaines Étapes

Prêt pour les [Démos de Niveau Avancé](../advanced/README.md) ?