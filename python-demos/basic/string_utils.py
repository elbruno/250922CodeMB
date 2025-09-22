"""
GitHub Copilot Demo: String Utilities
=====================================

This module demonstrates string manipulation functions using GitHub Copilot.
Practice writing clear prompts and let Copilot help generate string processing functions.

Copilot Tips:
- Describe the expected behavior in comments
- Use meaningful parameter names
- Provide examples in docstrings
"""

def reverse_string(text: str) -> str:
    """Reverse a string.
    
    Args:
        text: String to reverse
        
    Returns:
        Reversed string
        
    Example:
        >>> reverse_string("hello")
        'olleh'
    """
    # TODO: Use GitHub Copilot to implement string reversal
    return text[::-1]


def count_vowels(text: str) -> int:
    """Count the number of vowels in a string.
    
    Args:
        text: String to analyze
        
    Returns:
        Number of vowels (a, e, i, o, u) in the string
        
    Example:
        >>> count_vowels("hello world")
        3
    """
    # TODO: Use Copilot to count vowels (case-insensitive)
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome.
    
    A palindrome reads the same forwards and backwards.
    This function ignores spaces and case.
    
    Args:
        text: String to check
        
    Returns:
        True if the string is a palindrome, False otherwise
        
    Example:
        >>> is_palindrome("A man a plan a canal Panama")
        True
        >>> is_palindrome("hello")
        False
    """
    # TODO: Use Copilot to implement palindrome check
    # Hint: Remove spaces and convert to lowercase
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word in a string.
    
    Args:
        text: String to capitalize
        
    Returns:
        String with each word capitalized
        
    Example:
        >>> capitalize_words("hello world python")
        'Hello World Python'
    """
    # TODO: Use Copilot to implement word capitalization
    return " ".join(word.capitalize() for word in text.split())


def count_words(text: str) -> int:
    """Count the number of words in a string.
    
    Args:
        text: String to analyze
        
    Returns:
        Number of words in the string
        
    Example:
        >>> count_words("This is a test")
        4
    """
    # TODO: Use Copilot to count words
    return len(text.split())


def remove_duplicates(text: str) -> str:
    """Remove duplicate characters from a string while preserving order.
    
    Args:
        text: String to process
        
    Returns:
        String with duplicate characters removed
        
    Example:
        >>> remove_duplicates("hello")
        'helo'
    """
    # TODO: Use Copilot to remove duplicate characters
    result = ""
    seen = set()
    for char in text:
        if char not in seen:
            result += char
            seen.add(char)
    return result


def find_longest_word(text: str) -> str:
    """Find the longest word in a string.
    
    Args:
        text: String to search
        
    Returns:
        The longest word in the string
        
    Example:
        >>> find_longest_word("The quick brown fox")
        'quick'
    """
    # TODO: Use Copilot to find the longest word
    words = text.split()
    return max(words, key=len) if words else ""


def encrypt_caesar(text: str, shift: int = 3) -> str:
    """Encrypt text using Caesar cipher.
    
    Shifts each letter by the specified number of positions in the alphabet.
    Non-alphabetic characters remain unchanged.
    
    Args:
        text: Text to encrypt
        shift: Number of positions to shift (default: 3)
        
    Returns:
        Encrypted text
        
    Example:
        >>> encrypt_caesar("hello", 3)
        'khoor'
    """
    # TODO: Use Copilot to implement Caesar cipher encryption
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            shifted = ((ord(char) - ascii_offset + shift) % 26) + ascii_offset
            result += chr(shifted)
        else:
            result += char
    return result


def word_frequency(text: str) -> dict:
    """Count the frequency of each word in a string.
    
    Args:
        text: Text to analyze
        
    Returns:
        Dictionary with words as keys and frequencies as values
        
    Example:
        >>> word_frequency("the cat in the hat")
        {'the': 2, 'cat': 1, 'in': 1, 'hat': 1}
    """
    # TODO: Use Copilot to create word frequency counter
    # Hint: Convert to lowercase and split into words
    words = text.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency


if __name__ == "__main__":
    # Demo the string utilities
    print("=== GitHub Copilot String Utilities Demo ===")
    
    test_string = "Hello World"
    print(f"Original: '{test_string}'")
    print(f"Reversed: '{reverse_string(test_string)}'")
    print(f"Vowel count: {count_vowels(test_string)}")
    print(f"Word count: {count_words(test_string)}")
    
    print(f"\nCapitalized: '{capitalize_words('hello world python')}'")
    
    palindrome_test = "A man a plan a canal Panama"
    print(f"\nPalindrome test: '{palindrome_test}'")
    print(f"Is palindrome: {is_palindrome(palindrome_test)}")
    
    print(f"\nDuplicate removal: 'hello' -> '{remove_duplicates('hello')}'")
    
    long_text = "The quick brown fox jumps"
    print(f"\nLongest word in '{long_text}': '{find_longest_word(long_text)}'")
    
    cipher_text = "hello"
    encrypted = encrypt_caesar(cipher_text, 3)
    print(f"\nCaesar cipher: '{cipher_text}' -> '{encrypted}'")
    
    freq_text = "the cat in the hat"
    print(f"\nWord frequency in '{freq_text}':")
    for word, count in word_frequency(freq_text).items():
        print(f"  '{word}': {count}")