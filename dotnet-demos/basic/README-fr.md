# .NET C# Démos de Base - GitHub Copilot

*🌐 Langues disponibles : [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Ce dossier contient des exemples C# de base démontrant les capacités fondamentales de GitHub Copilot dans le développement .NET.

## 🎯 Objectifs d'Apprentissage

- Comprendre comment faire des prompts à GitHub Copilot pour la génération de code C#
- Apprendre à créer des applications console avec l'assistance de Copilot
- Pratiquer la programmation orientée objet avec l'aide de l'IA
- Générer des tests unitaires en utilisant Copilot

## 📁 Projets Démo

### 1. `BasicDemos` - Application Console
- **Compétences Copilot** : Syntaxe C#, E/S console, algorithmes de base
- **Ce que Vous Apprendrez** : Comment Copilot comprend les patterns C# et génère des implémentations

### Classes Démo dans BasicDemos :

#### `Calculator.cs` - Classe Calculatrice Simple
- **Compétences Copilot** : Génération de méthodes, opérations arithmétiques de base
- **Exemple de Prompt** : "Créer une classe calculatrice avec opérations de base"
- **Ce que Vous Apprendrez** : Générer des méthodes C# avec syntaxe appropriée

#### `StringUtilities.cs` - Manipulation de Chaînes
- **Compétences Copilot** : Opérations sur chaînes, usage LINQ
- **Exemple de Prompt** : "Créer des méthodes utilitaires de chaînes"
- **Ce que Vous Apprendrez** : Comment Copilot suggère des patterns C# modernes

#### `DataStructures.cs` - Structures de Données de Base
- **Compétences Copilot** : Collections génériques, algorithmes
- **Exemple de Prompt** : "Implémenter une classe stack générique"
- **Ce que Vous Apprendrez** : Générer des structures de données type-safe

#### `FileOperations.cs` - Gestion de Fichiers
- **Compétences Copilot** : E/S fichiers, async/await, gestion d'exceptions
- **Exemple de Prompt** : "Créer des méthodes async pour la lecture de fichiers"
- **Ce que Vous Apprendrez** : Patterns async modernes en C#

## 🚀 Comment Exécuter

1. **Naviguer vers le répertoire des démos .NET** :
   ```bash
   cd dotnet-demos
   ```

2. **Restaurer les packages** :
   ```bash
   dotnet restore
   ```

3. **Exécuter les démos de base** :
   ```bash
   cd basic/BasicDemos
   dotnet run
   ```

4. **Exécuter les tests unitaires** :
   ```bash
   dotnet test
   ```

## 💡 Conseils Copilot pour Débutants C#

### Écrire des Commentaires Efficaces pour C#
```csharp
// TODO: Créer une méthode qui calcule l'intérêt composé
// Paramètres: principal (decimal), taux (decimal), temps (int), compositions par an (int)
// Retourne: le montant final après intérêt composé
```

### Utiliser la Documentation XML
```csharp
/// <summary>
/// Calcule l'aire d'un cercle
/// </summary>
/// <param name="radius">Le rayon du cercle</param>
/// <returns>L'aire du cercle</returns>
public double CalculateCircleArea(double radius)
{
    // Copilot suggérera l'implémentation
}
```

### Exploiter les Propriétés C#
```csharp
public class Person
{
    // TODO: Créer des propriétés pour Name, Age, et Email avec validation
    // Name ne doit pas être null ou vide
    // Age doit être entre 0 et 150
    // Email doit contenir le symbole @
}
```

## 🎓 Exercices Pratiques

Essayez ces exercices pour pratiquer avec GitHub Copilot en C# :

1. **Convertisseur de Température** : Créer une classe statique avec méthodes pour convertir entre échelles de température
2. **Extensions de Liste** : Créer des méthodes d'extension pour List<T> pour trouver médiane, mode, etc.
3. **Générateur de Mot de Passe** : Créer une classe qui génère des mots de passe sécurisés avec critères personnalisables
4. **Validation de Données** : Créer des classes de validation basées sur attributs

## 📚 Patterns C# où Copilot Excelle

- **Requêtes LINQ** : Copilot est excellent pour suggérer des opérations LINQ
- **Patterns async/await** : Génial pour générer du code async moderne
- **Gestion d'exceptions** : Suggère des blocs try-catch appropriés
- **Implémentations d'interfaces** : Peut générer des implémentations de méthodes d'interfaces
- **Patterns de propriétés** : Comprend les variations de syntaxe des propriétés C#

## 🔧 Structure du Projet

```
BasicDemos/
├── BasicDemos.csproj       # Fichier projet
├── Program.cs              # Point d'entrée principal
├── Calculator.cs           # Démonstrations calculatrice
├── StringUtilities.cs      # Exemples manipulation chaînes
├── DataStructures.cs       # Implémentations structures données de base
├── FileOperations.cs       # Exemples E/S fichiers
└── Tests/
    └── BasicDemosTests.cs  # Tests unitaires
```

## 📚 Prochaines Étapes

Une fois que vous êtes à l'aise avec ces bases :
1. Passez aux [Démos de Niveau Intermédiaire](../medium/README.md)
2. Expérimentez avec vos propres projets C#
3. Pratiquez l'écriture de documentation XML claire
4. Apprenez à réviser et améliorer les suggestions de Copilot

## 🐛 Problèmes Courants

- **Déclarations using manquantes** : Copilot pourrait ne pas toujours inclure les directives using nécessaires
- **Méthodes async void** : Révisez les signatures de méthodes async pour assurer l'usage approprié d'async Task
- **Types de référence nullable** : Activez les types de référence nullable pour de meilleures suggestions Copilot

## 🔗 Ressources Supplémentaires

- [Documentation Microsoft C#](https://docs.microsoft.com/en-us/dotnet/csharp/)
- [Navigateur API .NET](https://docs.microsoft.com/en-us/dotnet/api/)
- [Conventions de Codage C#](https://docs.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)

---

**Rappelez-vous** : GitHub Copilot est plus efficace quand vous fournissez un contexte clair via commentaires, noms de méthodes et patterns de codage cohérents !