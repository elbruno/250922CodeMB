# Démos Python de Base - GitHub Copilot

*🌐 Langues disponibles : [English](README-en.md) | [Español](README.md) | [Italiano](README-it.md) | [Français](README-fr.md)*

Ce dossier contient des exemples Python de base démontrant les capacités fondamentales de GitHub Copilot.

## 🎯 Objectifs d'Apprentissage

- Comprendre comment faire des prompts efficaces avec GitHub Copilot
- Apprendre à générer des fonctions et classes simples
- Pratiquer avec des algorithmes de base et structures de données
- Créer des tests unitaires avec l'assistance de Copilot

## 📁 Fichiers de Démo

### 1. `calculator.py` - Calculatrice Simple
- **Compétences Copilot** : Génération de fonctions, arithmétique de base
- **Exemple de Prompt** : "Créer une classe calculatrice avec opérations de base"
- **Ce que Vous Apprendrez** : Comment Copilot comprend les signatures de fonctions et génère des implémentations

### 2. `string_utils.py` - Manipulation de Chaînes
- **Compétences Copilot** : Opérations sur chaînes, fonctions utilitaires
- **Exemple de Prompt** : "Créer des fonctions pour manipuler les chaînes"
- **Ce que Vous Apprendrez** : Générer des fonctions utilitaires avec bonne documentation

### 3. `data_structures.py` - Structures de Données de Base
- **Compétences Copilot** : Opérations listes/dictionnaires, algorithmes de base
- **Exemple de Prompt** : "Implémenter une pile et file simple"
- **Ce que Vous Apprendrez** : Comment Copilot comprend les modèles de structures de données

### 4. `file_operations.py` - Gestion de Fichiers
- **Compétences Copilot** : E/S fichiers, gestion d'erreurs
- **Exemple de Prompt** : "Créer des fonctions pour lire et écrire des fichiers en sécurité"
- **Ce que Vous Apprendrez** : Générer du code robuste pour la gestion de fichiers

## 🚀 Comment Exécuter

1. **Configurer l'environnement** :
   ```bash
   cd python-demos
   python -m venv venv
   source venv/bin/activate  # Sur Windows : venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Exécuter les démos individuelles** :
   ```bash
   cd basic
   python calculator.py
   python string_utils.py
   python data_structures.py
   python file_operations.py
   ```

3. **Exécuter les tests** :
   ```bash
   pytest test_*.py -v
   ```

## 💡 Conseils Copilot pour Débutants

### Écrire des Commentaires Efficaces
```python
# TODO: Créer une fonction qui calcule l'aire d'un cercle
# La fonction doit prendre le rayon comme paramètre et retourner l'aire
# Utiliser math.pi pour le calcul
```

### Utiliser des Noms de Fonction Descriptifs
```python
def calculate_circle_area(radius: float) -> float:
    # Copilot suggérera probablement l'implémentation correcte
    pass
```

### Fournir des Exemples dans les Commentaires
```python
def reverse_string(text: str) -> str:
    """
    Inverser une chaîne
    Exemple: reverse_string("bonjour") -> "ruojnob"
    """
    # Copilot peut inférer l'implémentation de l'exemple
    pass
```

## 🎓 Exercices Pratiques

Essayez ces exercices pour pratiquer avec GitHub Copilot :

1. **Convertisseur de Température** : Demandez à Copilot de créer des fonctions qui convertissent entre Celsius, Fahrenheit et Kelvin
2. **Utilitaires de Liste** : Générez des fonctions pour trouver max, min, moyenne d'une liste
3. **Validateur de Mot de Passe** : Créez une fonction qui valide la force des mots de passe
4. **Chiffrement Simple** : Implémentez un chiffre de César de base

## 📚 Prochaines Étapes

Une fois que vous êtes à l'aise avec ces bases :
1. Passez aux [Démos de Niveau Intermédiaire](../medium/README.md)
2. Expérimentez avec vos propres projets simples
3. Pratiquez l'écriture de prompts clairs et descriptifs
4. Apprenez à réviser et améliorer les suggestions de Copilot

## 🐛 Problèmes Courants

- **Copilot ne suggère pas** : Assurez-vous que vos prompts sont clairs et spécifiques
- **Mauvaises suggestions** : Fournissez plus de contexte ou d'exemples
- **Erreurs d'importation** : Assurez-vous d'avoir installé requirements.txt

---

**Rappelez-vous** : GitHub Copilot est un outil pour vous assister. Révisez et comprenez toujours le code qu'il génère !