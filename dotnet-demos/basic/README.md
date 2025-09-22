# .NET C# Demos Básicas - GitHub Copilot

*🌐 Idiomas disponibles: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Esta carpeta contiene ejemplos básicos de C# que demuestran las capacidades fundamentales de GitHub Copilot en el desarrollo .NET.

## 🎯 Objetivos de Aprendizaje

- Entender cómo dar prompts a GitHub Copilot para generación de código C#
- Aprender a crear aplicaciones de consola con asistencia de Copilot
- Practicar programación orientada a objetos con ayuda de IA
- Generar pruebas unitarias usando Copilot

## 📁 Proyectos Demo

### 1. `BasicDemos` - Aplicación de Consola
- **Habilidades de Copilot**: Sintaxis C#, E/S de consola, algoritmos básicos
- **Lo que Aprenderás**: Cómo Copilot entiende los patrones de C# y genera implementaciones

### Clases Demo en BasicDemos:

#### `Calculator.cs` - Clase Calculadora Simple
- **Habilidades de Copilot**: Generación de métodos, operaciones aritméticas básicas
- **Ejemplo de Prompt**: "Crear una clase calculadora con operaciones básicas"
- **Lo que Aprenderás**: Generar métodos C# con sintaxis adecuada

#### `StringUtilities.cs` - Manipulación de Cadenas
- **Habilidades de Copilot**: Operaciones de cadenas, uso de LINQ
- **Ejemplo de Prompt**: "Crear métodos utilitarios de cadenas"
- **Lo que Aprenderás**: Cómo Copilot sugiere patrones modernos de C#

#### `DataStructures.cs` - Estructuras de Datos Básicas
- **Habilidades de Copilot**: Colecciones genéricas, algoritmos
- **Ejemplo de Prompt**: "Implementar una clase stack genérica"
- **Lo que Aprenderás**: Generar estructuras de datos type-safe

#### `FileOperations.cs` - Manejo de Archivos
- **Habilidades de Copilot**: E/S de archivos, async/await, manejo de excepciones
- **Ejemplo de Prompt**: "Crear métodos async para lectura de archivos"
- **Lo que Aprenderás**: Patrones async modernos en C#

## 🚀 Cómo Ejecutar

1. **Navegar al directorio de demos .NET**:
   ```bash
   cd dotnet-demos
   ```

2. **Restaurar paquetes**:
   ```bash
   dotnet restore
   ```

3. **Ejecutar las demos básicas**:
   ```bash
   cd basic/BasicDemos
   dotnet run
   ```

4. **Ejecutar pruebas unitarias**:
   ```bash
   dotnet test
   ```

## 💡 Consejos de Copilot para Principiantes de C#

### Escribir Comentarios Efectivos para C#
```csharp
// TODO: Crear un método que calcule interés compuesto
// Parámetros: principal (decimal), tasa (decimal), tiempo (int), compuestos por año (int)
// Retorna: el monto final después del interés compuesto
```

### Usar Documentación XML
```csharp
/// <summary>
/// Calcula el área de un círculo
/// </summary>
/// <param name="radius">El radio del círculo</param>
/// <returns>El área del círculo</returns>
public double CalculateCircleArea(double radius)
{
    // Copilot sugerirá la implementación
}
```

### Aprovechar las Propiedades de C#
```csharp
public class Person
{
    // TODO: Crear propiedades para Name, Age, y Email con validación
    // Name no debe ser null o vacío
    // Age debe estar entre 0 y 150
    // Email debe contener el símbolo @
}
```

## 🎓 Ejercicios de Práctica

Intenta estos ejercicios para practicar con GitHub Copilot en C#:

1. **Conversor de Temperatura**: Crear una clase estática con métodos para convertir entre escalas de temperatura
2. **Extensiones de Lista**: Crear métodos de extensión para List<T> para encontrar mediana, moda, etc.
3. **Generador de Contraseñas**: Crear una clase que genere contraseñas seguras con criterios personalizables
4. **Validación de Datos**: Crear clases de validación basadas en atributos

## 📚 Patrones de C# en los que Copilot Destaca

- **Consultas LINQ**: Copilot es excelente sugiriendo operaciones LINQ
- **Patrones async/await**: Genial generando código async moderno
- **Manejo de excepciones**: Sugiere bloques try-catch apropiados
- **Implementaciones de interfaces**: Puede generar implementaciones de métodos de interfaces
- **Patrones de propiedades**: Entiende las variaciones de sintaxis de propiedades de C#

## 🔧 Estructura del Proyecto

```
BasicDemos/
├── BasicDemos.csproj       # Archivo de proyecto
├── Program.cs              # Punto de entrada principal
├── Calculator.cs           # Demostraciones de calculadora
├── StringUtilities.cs      # Ejemplos de manipulación de cadenas
├── DataStructures.cs       # Implementaciones de estructuras de datos básicas
├── FileOperations.cs       # Ejemplos de E/S de archivos
└── Tests/
    └── BasicDemosTests.cs  # Pruebas unitarias
```

## 📚 Próximos Pasos

Una vez que te sientas cómodo con estos conceptos básicos:
1. Avanza a [Demos de Nivel Intermedio](../medium/README.md)
2. Experimenta con tus propios proyectos de C#
3. Practica escribir documentación XML clara
4. Aprende a revisar y mejorar las sugerencias de Copilot

## 🐛 Problemas Comunes

- **Declaraciones using faltantes**: Copilot podría no incluir siempre las directivas using necesarias
- **Métodos async void**: Revisa las firmas de métodos async para asegurar el uso adecuado de async Task
- **Tipos de referencia nullable**: Habilita los tipos de referencia nullable para mejores sugerencias de Copilot

## 🔗 Recursos Adicionales

- [Documentación de Microsoft C#](https://docs.microsoft.com/en-us/dotnet/csharp/)
- [Navegador de API .NET](https://docs.microsoft.com/en-us/dotnet/api/)
- [Convenciones de Codificación C#](https://docs.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)

---

**Recuerda**: ¡GitHub Copilot es más efectivo cuando proporcionas contexto claro a través de comentarios, nombres de métodos y patrones de codificación consistentes!