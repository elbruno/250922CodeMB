# .NET C# Demo di Base - GitHub Copilot

*🌐 Lingue disponibili: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Questa cartella contiene esempi C# di base che dimostrano le capacità fondamentali di GitHub Copilot nello sviluppo .NET.

## 🎯 Obiettivi di Apprendimento

- Capire come fare prompt a GitHub Copilot per la generazione di codice C#
- Imparare a creare applicazioni console con l'assistenza di Copilot
- Praticare programmazione orientata agli oggetti con aiuto IA
- Generare test unitari usando Copilot

## 📁 Progetti Demo

### 1. `BasicDemos` - Applicazione Console
- **Competenze Copilot**: Sintassi C#, I/O console, algoritmi di base
- **Cosa Imparerai**: Come Copilot comprende i pattern C# e genera implementazioni

### Classi Demo in BasicDemos:

#### `Calculator.cs` - Classe Calcolatrice Semplice
- **Competenze Copilot**: Generazione metodi, operazioni aritmetiche di base
- **Esempio Prompt**: "Creare una classe calcolatrice con operazioni di base"
- **Cosa Imparerai**: Generare metodi C# con sintassi appropriata

#### `StringUtilities.cs` - Manipolazione Stringhe
- **Competenze Copilot**: Operazioni stringhe, uso LINQ
- **Esempio Prompt**: "Creare metodi utilità per stringhe"
- **Cosa Imparerai**: Come Copilot suggerisce pattern C# moderni

#### `DataStructures.cs` - Strutture Dati di Base
- **Competenze Copilot**: Collezioni generiche, algoritmi
- **Esempio Prompt**: "Implementare una classe stack generica"
- **Cosa Imparerai**: Generare strutture dati type-safe

#### `FileOperations.cs` - Gestione File
- **Competenze Copilot**: I/O file, async/await, gestione eccezioni
- **Esempio Prompt**: "Creare metodi async per lettura file"
- **Cosa Imparerai**: Pattern async moderni in C#

## 🚀 Come Eseguire

1. **Navigare alla directory demo .NET**:
   ```bash
   cd dotnet-demos
   ```

2. **Ripristinare pacchetti**:
   ```bash
   dotnet restore
   ```

3. **Eseguire le demo di base**:
   ```bash
   cd basic/BasicDemos
   dotnet run
   ```

4. **Eseguire test unitari**:
   ```bash
   dotnet test
   ```

## 💡 Consigli Copilot per Principianti C#

### Scrivere Commenti Efficaci per C#
```csharp
// TODO: Creare un metodo che calcola interesse composto
// Parametri: principale (decimal), tasso (decimal), tempo (int), composti per anno (int)
// Ritorna: l'importo finale dopo interesse composto
```

### Usare Documentazione XML
```csharp
/// <summary>
/// Calcola l'area di un cerchio
/// </summary>
/// <param name="radius">Il raggio del cerchio</param>
/// <returns>L'area del cerchio</returns>
public double CalculateCircleArea(double radius)
{
    // Copilot suggerirà l'implementazione
}
```

### Sfruttare le Proprietà C#
```csharp
public class Person
{
    // TODO: Creare proprietà per Name, Age, ed Email con validazione
    // Name non deve essere null o vuoto
    // Age deve essere tra 0 e 150
    // Email deve contenere il simbolo @
}
```

## 🎓 Esercizi Pratici

Prova questi esercizi per praticare con GitHub Copilot in C#:

1. **Convertitore Temperatura**: Creare una classe statica con metodi per convertire tra scale di temperatura
2. **Estensioni Lista**: Creare metodi di estensione per List<T> per trovare mediana, moda, ecc.
3. **Generatore Password**: Creare una classe che genera password sicure con criteri personalizzabili
4. **Validazione Dati**: Creare classi di validazione basate su attributi

## 📚 Pattern C# dove Copilot Eccelle

- **Query LINQ**: Copilot è eccellente nel suggerire operazioni LINQ
- **Pattern async/await**: Ottimo nel generare codice async moderno
- **Gestione eccezioni**: Suggerisce blocchi try-catch appropriati
- **Implementazioni interfacce**: Può generare implementazioni di metodi di interfacce
- **Pattern proprietà**: Comprende le variazioni di sintassi delle proprietà C#

## 🔧 Struttura Progetto

```
BasicDemos/
├── BasicDemos.csproj       # File progetto
├── Program.cs              # Punto ingresso principale
├── Calculator.cs           # Dimostrazioni calcolatrice
├── StringUtilities.cs      # Esempi manipolazione stringhe
├── DataStructures.cs       # Implementazioni strutture dati di base
├── FileOperations.cs       # Esempi I/O file
└── Tests/
    └── BasicDemosTests.cs  # Test unitari
```

## 📚 Prossimi Passi

Una volta che ti senti a tuo agio con queste basi:
1. Passa alle [Demo di Livello Intermedio](../medium/README.md)
2. Sperimenta con i tuoi progetti C#
3. Pratica scrivendo documentazione XML chiara
4. Impara a rivedere e migliorare i suggerimenti di Copilot

## 🐛 Problemi Comuni

- **Dichiarazioni using mancanti**: Copilot potrebbe non includere sempre le direttive using necessarie
- **Metodi async void**: Rivedi le firme dei metodi async per assicurare l'uso appropriato di async Task
- **Tipi di riferimento nullable**: Abilita i tipi di riferimento nullable per migliori suggerimenti Copilot

## 🔗 Risorse Aggiuntive

- [Documentazione Microsoft C#](https://docs.microsoft.com/en-us/dotnet/csharp/)
- [Browser API .NET](https://docs.microsoft.com/en-us/dotnet/api/)
- [Convenzioni di Codifica C#](https://docs.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)

---

**Ricorda**: GitHub Copilot è più efficace quando fornisci contesto chiaro tramite commenti, nomi di metodi e pattern di codifica coerenti!