# Demo Python di Base - GitHub Copilot

*🌐 Lingue disponibili: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Questa cartella contiene esempi Python di base che dimostrano le capacità fondamentali di GitHub Copilot.

## 🎯 Obiettivi di Apprendimento

- Capire come fare prompt efficaci con GitHub Copilot
- Imparare a generare funzioni e classi semplici
- Praticare con algoritmi di base e strutture dati
- Creare test unitari con l'assistenza di Copilot

## 📁 File Demo

### 1. `calculator.py` - Calcolatrice Semplice
- **Competenze Copilot**: Generazione funzioni, aritmetica di base
- **Esempio Prompt**: "Creare una classe calcolatrice con operazioni di base"
- **Cosa Imparerai**: Come Copilot comprende le firme delle funzioni e genera implementazioni

### 2. `string_utils.py` - Manipolazione Stringhe
- **Competenze Copilot**: Operazioni stringhe, funzioni utilità
- **Esempio Prompt**: "Creare funzioni per manipolare stringhe"
- **Cosa Imparerai**: Generare funzioni utilità con buona documentazione

### 3. `data_structures.py` - Strutture Dati di Base
- **Competenze Copilot**: Operazioni liste/dizionari, algoritmi di base
- **Esempio Prompt**: "Implementare uno stack e queue semplici"
- **Cosa Imparerai**: Come Copilot comprende i pattern delle strutture dati

### 4. `file_operations.py` - Gestione File
- **Competenze Copilot**: I/O file, gestione errori
- **Esempio Prompt**: "Creare funzioni per leggere e scrivere file in sicurezza"
- **Cosa Imparerai**: Generare codice robusto per la gestione file

## 🚀 Come Eseguire

1. **Configurare ambiente**:
   ```bash
   cd python-demos
   python -m venv venv
   source venv/bin/activate  # Su Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Eseguire demo individuali**:
   ```bash
   cd basic
   python calculator.py
   python string_utils.py
   python data_structures.py
   python file_operations.py
   ```

3. **Eseguire test**:
   ```bash
   pytest test_*.py -v
   ```

## 💡 Consigli Copilot per Principianti

### Scrivere Commenti Efficaci
```python
# TODO: Creare una funzione che calcola l'area di un cerchio
# La funzione deve prendere il raggio come parametro e restituire l'area
# Usare math.pi per il calcolo
```

### Usare Nomi Funzione Descrittivi
```python
def calculate_circle_area(radius: float) -> float:
    # Copilot probabilmente suggerirà l'implementazione corretta
    pass
```

### Fornire Esempi nei Commenti
```python
def reverse_string(text: str) -> str:
    """
    Invertire una stringa
    Esempio: reverse_string("ciao") -> "oaic"
    """
    # Copilot può inferire l'implementazione dall'esempio
    pass
```

## 🎓 Esercizi Pratici

Prova questi esercizi per praticare con GitHub Copilot:

1. **Convertitore Temperatura**: Chiedi a Copilot di creare funzioni che convertono tra Celsius, Fahrenheit e Kelvin
2. **Utilità Lista**: Genera funzioni per trovare max, min, media di una lista
3. **Validatore Password**: Crea una funzione che valida la forza delle password
4. **Crittografia Semplice**: Implementa un cifrario di Cesare base

## 📚 Prossimi Passi

Una volta che ti senti a tuo agio con queste basi:
1. Passa alle [Demo di Livello Intermedio](../medium/README.md)
2. Sperimenta con i tuoi progetti semplici
3. Pratica scrivendo prompt chiari e descrittivi
4. Impara a rivedere e migliorare i suggerimenti di Copilot

## 🐛 Problemi Comuni

- **Copilot non suggerisce**: Assicurati che i tuoi prompt siano chiari e specifici
- **Suggerimenti sbagliati**: Fornisci più contesto o esempi
- **Errori di importazione**: Assicurati di aver installato requirements.txt

---

**Ricorda**: GitHub Copilot è uno strumento per assisterti. Rivedi e comprendi sempre il codice che genera!