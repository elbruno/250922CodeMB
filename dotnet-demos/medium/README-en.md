# .NET C# Medium Demos - GitHub Copilot

*🌐 Available languages: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

This folder contains intermediate C# examples demonstrating more advanced GitHub Copilot capabilities.

## 🎯 Learning Objectives

- Use Copilot for Web API development with ASP.NET Core
- Generate Entity Framework database code
- Create dependency injection patterns
- Build middleware and configuration management

## 📁 Demo Projects

### 1. `WebApiDemo` - ASP.NET Core Web API
- **Copilot Skills**: Controllers, routing, middleware, swagger
- **What You'll Learn**: Building RESTful services with proper architecture

### 2. `DatabaseDemo` - Entity Framework Integration
- **Copilot Skills**: DbContext, migrations, LINQ queries
- **What You'll Learn**: Database operations and ORM patterns

## 🚀 How to Run

1. **Create Web API project**:
   ```bash
   cd medium
   dotnet new webapi -n WebApiDemo
   dotnet sln ../CopilotDemos.sln add WebApiDemo/WebApiDemo.csproj
   ```

2. **Run the API**:
   ```bash
   cd WebApiDemo
   dotnet run
   ```

3. **Access Swagger UI**: http://localhost:5000/swagger

## 💡 Advanced Copilot Tips

### Web API Patterns
```csharp
// TODO: Create a controller with CRUD operations
// Include proper HTTP status codes and response models
// Add input validation and error handling
```

### Database Integration
```csharp
// TODO: Create Entity Framework models for a blog system
// Include User, Post, and Comment entities with relationships
```

## 📚 Next Steps

Ready for [Advanced Level Demos](../advanced/README.md)?