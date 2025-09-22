# .NET C# Demos Intermedias - GitHub Copilot

*🌐 Idiomas disponibles: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Esta carpeta contiene ejemplos intermedios de C# que demuestran capacidades más avanzadas de GitHub Copilot.

## 🎯 Objetivos de Aprendizaje

- Usar Copilot para desarrollo de Web API con ASP.NET Core
- Generar código de base de datos con Entity Framework
- Crear patrones de inyección de dependencias
- Construir middleware y gestión de configuración

## 📁 Proyectos Demo

### 1. `WebApiDemo` - Web API de ASP.NET Core
- **Habilidades de Copilot**: Controladores, enrutamiento, middleware, swagger
- **Lo que Aprenderás**: Construir servicios RESTful con arquitectura adecuada

### 2. `DatabaseDemo` - Integración con Entity Framework
- **Habilidades de Copilot**: DbContext, migraciones, consultas LINQ
- **Lo que Aprenderás**: Operaciones de base de datos y patrones ORM

## 🚀 Cómo Ejecutar

1. **Crear proyecto Web API**:
   ```bash
   cd medium
   dotnet new webapi -n WebApiDemo
   dotnet sln ../CopilotDemos.sln add WebApiDemo/WebApiDemo.csproj
   ```

2. **Ejecutar la API**:
   ```bash
   cd WebApiDemo
   dotnet run
   ```

3. **Acceder a Swagger UI**: http://localhost:5000/swagger

## 💡 Consejos Avanzados de Copilot

### Patrones de Web API
```csharp
// TODO: Crear un controlador con operaciones CRUD
// Incluir códigos de estado HTTP apropiados y modelos de respuesta
// Agregar validación de entrada y manejo de errores
```

### Integración de Base de Datos
```csharp
// TODO: Crear modelos Entity Framework para un sistema de blog
// Incluir entidades User, Post, y Comment con relaciones
```

## 📚 Próximos Pasos

¿Listo para [Demos de Nivel Avanzado](../advanced/README.md)?