# Python Basic Demos - GitHub Copilot

*🌐 Available languages: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

This folder contains basic Python examples demonstrating fundamental GitHub Copilot capabilities.

## 🎯 Learning Objectives

- Understand how to prompt GitHub Copilot effectively
- Learn to generate simple functions and classes
- Practice with basic algorithms and data structures
- Create unit tests with Copilot assistance

## 📁 Demo Files

### 1. `calculator.py` - Simple Calculator
- **Copilot Skills**: Function generation, basic arithmetic
- **Prompt Example**: "Create a calculator class with basic operations"
- **What You'll Learn**: How Copilot understands function signatures and generates implementations

### 2. `string_utils.py` - String Manipulation
- **Copilot Skills**: String operations, utility functions
- **Prompt Example**: "Create functions to manipulate strings"
- **What You'll Learn**: Generating utility functions with good documentation

### 3. `data_structures.py` - Basic Data Structures
- **Copilot Skills**: List/dict operations, basic algorithms
- **Prompt Example**: "Implement a simple stack and queue"
- **What You'll Learn**: How Copilot understands data structure patterns

### 4. `file_operations.py` - File Handling
- **Copilot Skills**: File I/O, error handling
- **Prompt Example**: "Create functions to read and write files safely"
- **What You'll Learn**: Generating robust file handling code

## 🚀 How to Run

1. **Set up environment**:
   ```bash
   cd python-demos
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run individual demos**:
   ```bash
   cd basic
   python calculator.py
   python string_utils.py
   python data_structures.py
   python file_operations.py
   ```

3. **Run tests**:
   ```bash
   pytest test_*.py -v
   ```

## 💡 Copilot Tips for Beginners

### Writing Effective Comments
```python
# TODO: Create a function that calculates the area of a circle
# The function should take radius as parameter and return the area
# Use math.pi for the calculation
```

### Using Descriptive Function Names
```python
def calculate_circle_area(radius: float) -> float:
    # Copilot will likely suggest the correct implementation
    pass
```

### Providing Examples in Comments
```python
def reverse_string(text: str) -> str:
    """
    Reverse a string
    Example: reverse_string("hello") -> "olleh"
    """
    # Copilot can infer the implementation from the example
    pass
```

## 🎓 Practice Exercises

Try these exercises to practice with GitHub Copilot:

1. **Temperature Converter**: Ask Copilot to create functions that convert between Celsius, Fahrenheit, and Kelvin
2. **List Utilities**: Generate functions to find max, min, average of a list
3. **Password Validator**: Create a function that validates password strength
4. **Simple Encryption**: Implement a basic Caesar cipher

## 📚 Next Steps

Once you're comfortable with these basics:
1. Move to [Medium Level Demos](../medium/README.md)
2. Experiment with your own simple projects
3. Practice writing clear, descriptive prompts
4. Learn to review and improve Copilot suggestions

## 🐛 Common Issues

- **Copilot not suggesting**: Make sure your prompts are clear and specific
- **Wrong suggestions**: Provide more context or examples
- **Import errors**: Ensure you've installed requirements.txt

---

**Remember**: GitHub Copilot is a tool to assist you. Always review and understand the code it generates!