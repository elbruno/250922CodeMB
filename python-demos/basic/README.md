# Python Demos Básicas - GitHub Copilot

*🌐 Idiomas disponibles: [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Esta carpeta contiene ejemplos básicos de Python que demuestran las capacidades fundamentales de GitHub Copilot.

## 🎯 Objetivos de Aprendizaje

- Entender cómo dar prompts efectivos a GitHub Copilot
- Aprender a generar funciones y clases simples
- Practicar con algoritmos básicos y estructuras de datos
- Crear pruebas unitarias con asistencia de Copilot

## 📁 Archivos de Demo

### 1. `calculator.py` - Calculadora Simple
- **Habilidades de Copilot**: Generación de funciones, aritmética básica
- **Ejemplo de Prompt**: "Crear una clase calculadora con operaciones básicas"
- **Lo que Aprenderás**: Cómo Copilot entiende las firmas de funciones y genera implementaciones

### 2. `string_utils.py` - Manipulación de Cadenas
- **Habilidades de Copilot**: Operaciones de cadenas, funciones utilitarias
- **Ejemplo de Prompt**: "Crear funciones para manipular cadenas"
- **Lo que Aprenderás**: Generar funciones utilitarias con buena documentación

### 3. `data_structures.py` - Estructuras de Datos Básicas
- **Habilidades de Copilot**: Operaciones con listas/diccionarios, algoritmos básicos
- **Ejemplo de Prompt**: "Implementar una pila y cola simple"
- **Lo que Aprenderás**: Cómo Copilot entiende los patrones de estructuras de datos

### 4. `file_operations.py` - Manejo de Archivos
- **Habilidades de Copilot**: E/S de archivos, manejo de errores
- **Ejemplo de Prompt**: "Crear funciones para leer y escribir archivos de forma segura"
- **Lo que Aprenderás**: Generar código robusto para manejo de archivos

## 🚀 Cómo Ejecutar

1. **Configurar entorno**:
   ```bash
   cd python-demos
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Ejecutar demos individuales**:
   ```bash
   cd basic
   python calculator.py
   python string_utils.py
   python data_structures.py
   python file_operations.py
   ```

3. **Ejecutar pruebas**:
   ```bash
   pytest test_*.py -v
   ```

## 💡 Consejos de Copilot para Principiantes

### Escribir Comentarios Efectivos
```python
# TODO: Crear una función que calcule el área de un círculo
# La función debe tomar el radio como parámetro y devolver el área
# Usar math.pi para el cálculo
```

### Usar Nombres de Función Descriptivos
```python
def calculate_circle_area(radius: float) -> float:
    # Copilot probablemente sugerirá la implementación correcta
    pass
```

### Proporcionar Ejemplos en Comentarios
```python
def reverse_string(text: str) -> str:
    """
    Invertir una cadena
    Ejemplo: reverse_string("hola") -> "aloh"
    """
    # Copilot puede inferir la implementación del ejemplo
    pass
```

## 🎓 Ejercicios de Práctica

Intenta estos ejercicios para practicar con GitHub Copilot:

1. **Conversor de Temperatura**: Pide a Copilot que cree funciones que conviertan entre Celsius, Fahrenheit y Kelvin
2. **Utilidades de Lista**: Genera funciones para encontrar máximo, mínimo, promedio de una lista
3. **Validador de Contraseñas**: Crea una función que valide la fortaleza de contraseñas
4. **Cifrado Simple**: Implementa un cifrado César básico

## 📚 Próximos Pasos

Una vez que te sientas cómodo con estos conceptos básicos:
1. Avanza a [Demos de Nivel Intermedio](../medium/README.md)
2. Experimenta con tus propios proyectos simples
3. Practica escribir prompts claros y descriptivos
4. Aprende a revisar y mejorar las sugerencias de Copilot

## 🐛 Problemas Comunes

- **Copilot no sugiere**: Asegúrate de que tus prompts sean claros y específicos
- **Sugerencias incorrectas**: Proporciona más contexto o ejemplos
- **Errores de importación**: Asegúrate de haber instalado requirements.txt

---

**Recuerda**: GitHub Copilot es una herramienta para asistirte. ¡Siempre revisa y entiende el código que genera!