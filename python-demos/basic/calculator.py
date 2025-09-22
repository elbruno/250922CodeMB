"""
GitHub Copilot Demo: Basic Calculator
======================================

This module demonstrates how to use GitHub Copilot to create a simple calculator.
Try using Copilot to generate the implementations by providing clear function signatures
and comments describing what each function should do.

Copilot Tips:
- Use descriptive function names
- Write clear docstrings
- Provide examples in comments
"""

import math
from typing import Union

class Calculator:
    """A simple calculator class for basic arithmetic operations."""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers together.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            Sum of a and b
            
        Example:
            >>> calc = Calculator()
            >>> calc.add(2, 3)
            5.0
        """
        # TODO: Use GitHub Copilot to generate this implementation
        # Hint: Write a comment like "# Return the sum of a and b"
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a.
        
        Args:
            a: Number to subtract from
            b: Number to subtract
            
        Returns:
            Difference of a and b
        """
        # TODO: Use Copilot here
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            Product of a and b
        """
        # TODO: Use Copilot here
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Divide a by b.
        
        Args:
            a: Dividend
            b: Divisor
            
        Returns:
            Quotient of a and b
            
        Raises:
            ValueError: If b is zero
        """
        # TODO: Use Copilot to generate division with error handling
        # Hint: Add a comment about checking for zero division
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, base: float, exponent: float) -> float:
        """Calculate base raised to the power of exponent.
        
        Args:
            base: Base number
            exponent: Exponent
            
        Returns:
            base^exponent
        """
        # TODO: Use Copilot to implement power function
        return base ** exponent
    
    def square_root(self, number: float) -> float:
        """Calculate square root of a number.
        
        Args:
            number: Number to find square root of
            
        Returns:
            Square root of the number
            
        Raises:
            ValueError: If number is negative
        """
        # TODO: Use Copilot to implement square root with error handling
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(number)


# TODO: Use GitHub Copilot to create utility functions
def calculate_circle_area(radius: float) -> float:
    """Calculate the area of a circle given its radius.
    
    Formula: π * r²
    
    Args:
        radius: Radius of the circle
        
    Returns:
        Area of the circle
    """
    # TODO: Let Copilot suggest the implementation
    # Hint: Use math.pi
    return math.pi * radius ** 2


def calculate_triangle_area(base: float, height: float) -> float:
    """Calculate the area of a triangle.
    
    Formula: (base * height) / 2
    
    Args:
        base: Base of the triangle
        height: Height of the triangle
        
    Returns:
        Area of the triangle
    """
    # TODO: Use Copilot here
    return (base * height) / 2


def is_even(number: int) -> bool:
    """Check if a number is even.
    
    Args:
        number: Number to check
        
    Returns:
        True if even, False if odd
        
    Example:
        >>> is_even(4)
        True
        >>> is_even(3)
        False
    """
    # TODO: Use Copilot to implement even number check
    return number % 2 == 0


if __name__ == "__main__":
    # Demo the calculator
    calc = Calculator()
    
    print("=== GitHub Copilot Calculator Demo ===")
    print(f"Addition: 10 + 5 = {calc.add(10, 5)}")
    print(f"Subtraction: 10 - 5 = {calc.subtract(10, 5)}")
    print(f"Multiplication: 10 * 5 = {calc.multiply(10, 5)}")
    print(f"Division: 10 / 5 = {calc.divide(10, 5)}")
    print(f"Power: 2^3 = {calc.power(2, 3)}")
    print(f"Square root: √16 = {calc.square_root(16)}")
    
    print("\n=== Utility Functions ===")
    print(f"Circle area (radius=5): {calculate_circle_area(5):.2f}")
    print(f"Triangle area (base=10, height=6): {calculate_triangle_area(10, 6)}")
    print(f"Is 8 even? {is_even(8)}")
    print(f"Is 7 even? {is_even(7)}")