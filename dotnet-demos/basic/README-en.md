# .NET C# Basic Demos - GitHub Copilot

*🌐 Available languages: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

This folder contains basic C# examples demonstrating fundamental GitHub Copilot capabilities in .NET development.

## 🎯 Learning Objectives

- Understand how to prompt GitHub Copilot for C# code generation
- Learn to create console applications with Copilot assistance
- Practice object-oriented programming with AI help
- Generate unit tests using Copilot

## 📁 Demo Projects

### 1. `BasicDemos` - Console Application
- **Copilot Skills**: C# syntax, console I/O, basic algorithms
- **What You'll Learn**: How Copilot understands C# patterns and generates implementations

### Demo Classes in BasicDemos:

#### `Calculator.cs` - Simple Calculator Class
- **Copilot Skills**: Method generation, basic arithmetic operations
- **Prompt Example**: "Create a calculator class with basic operations"
- **What You'll Learn**: Generating C# methods with proper syntax

#### `StringUtilities.cs` - String Manipulation
- **Copilot Skills**: String operations, LINQ usage
- **Prompt Example**: "Create string utility methods"
- **What You'll Learn**: How Copilot suggests modern C# patterns

#### `DataStructures.cs` - Basic Data Structures
- **Copilot Skills**: Generic collections, algorithms
- **Prompt Example**: "Implement a generic stack class"
- **What You'll Learn**: Generating type-safe data structures

#### `FileOperations.cs` - File Handling
- **Copilot Skills**: File I/O, async/await, exception handling
- **Prompt Example**: "Create async file reading methods"
- **What You'll Learn**: Modern async patterns in C#

## 🚀 How to Run

1. **Navigate to the .NET demos directory**:
   ```bash
   cd dotnet-demos
   ```

2. **Restore packages**:
   ```bash
   dotnet restore
   ```

3. **Run the basic demos**:
   ```bash
   cd basic/BasicDemos
   dotnet run
   ```

4. **Run unit tests**:
   ```bash
   dotnet test
   ```

## 💡 Copilot Tips for C# Beginners

### Writing Effective Comments for C#
```csharp
// TODO: Create a method that calculates compound interest
// Parameters: principal (decimal), rate (decimal), time (int), compounds per year (int)
// Returns: the final amount after compound interest
```

### Using XML Documentation
```csharp
/// <summary>
/// Calculates the area of a circle
/// </summary>
/// <param name="radius">The radius of the circle</param>
/// <returns>The area of the circle</returns>
public double CalculateCircleArea(double radius)
{
    // Copilot will suggest the implementation
}
```

### Leveraging C# Properties
```csharp
public class Person
{
    // TODO: Create properties for Name, Age, and Email with validation
    // Name should not be null or empty
    // Age should be between 0 and 150
    // Email should contain @ symbol
}
```

## 🎓 Practice Exercises

Try these exercises to practice with GitHub Copilot in C#:

1. **Temperature Converter**: Create a static class with methods to convert between temperature scales
2. **List Extensions**: Create extension methods for List<T> to find median, mode, etc.
3. **Password Generator**: Create a class that generates secure passwords with customizable criteria
4. **Data Validation**: Create attribute-based validation classes

## 📚 C# Patterns Copilot Excels At

- **LINQ queries**: Copilot is excellent at suggesting LINQ operations
- **Async/await patterns**: Great at generating modern async code
- **Exception handling**: Suggests appropriate try-catch blocks
- **Interface implementations**: Can generate interface method implementations
- **Property patterns**: Understands C# property syntax variations

## 🔧 Project Structure

```
BasicDemos/
├── BasicDemos.csproj       # Project file
├── Program.cs              # Main entry point
├── Calculator.cs           # Calculator demonstrations
├── StringUtilities.cs      # String manipulation examples
├── DataStructures.cs       # Basic data structure implementations
├── FileOperations.cs       # File I/O examples
└── Tests/
    └── BasicDemosTests.cs  # Unit tests
```

## 📚 Next Steps

Once you're comfortable with these basics:
1. Move to [Medium Level Demos](../medium/README.md)
2. Experiment with your own C# projects
3. Practice writing clear XML documentation
4. Learn to review and improve Copilot suggestions

## 🐛 Common Issues

- **Missing using statements**: Copilot might not always include necessary using directives
- **Async void methods**: Review async method signatures to ensure proper async Task usage
- **Nullable reference types**: Enable nullable reference types for better Copilot suggestions

## 🔗 Additional Resources

- [Microsoft C# Documentation](https://docs.microsoft.com/en-us/dotnet/csharp/)
- [.NET API Browser](https://docs.microsoft.com/en-us/dotnet/api/)
- [C# Coding Conventions](https://docs.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)

---

**Remember**: GitHub Copilot is most effective when you provide clear context through comments, method names, and consistent coding patterns!