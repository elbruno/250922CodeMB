"""
GitHub Copilot Demo: Unit Tests for Calculator
=============================================

This module demonstrates how to use GitHub Copilot to generate unit tests.
Practice writing test cases and let Copilot help with test implementation.

Copilot Tips:
- Write descriptive test method names
- Use clear assertions
- Test both normal and edge cases
- Let Copilot suggest test scenarios
"""

import pytest
import math
from calculator import Calculator, calculate_circle_area, calculate_triangle_area, is_even


class TestCalculator:
    """Test cases for the Calculator class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # TODO: Use GitHub Copilot to create calculator instance
        self.calc = Calculator()
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers."""
        # TODO: Use Copilot to generate addition test cases
        assert self.calc.add(2, 3) == 5
        assert self.calc.add(10, 15) == 25
        assert self.calc.add(0, 5) == 5
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        # TODO: Use Copilot to generate negative number test cases
        assert self.calc.add(-2, -3) == -5
        assert self.calc.add(-10, 5) == -5
        assert self.calc.add(10, -5) == 5
    
    def test_subtract(self):
        """Test subtraction operations."""
        # TODO: Use Copilot to generate subtraction test cases
        assert self.calc.subtract(10, 5) == 5
        assert self.calc.subtract(5, 10) == -5
        assert self.calc.subtract(-5, -10) == 5
        assert self.calc.subtract(0, 5) == -5
    
    def test_multiply(self):
        """Test multiplication operations."""
        # TODO: Use Copilot to generate multiplication test cases
        assert self.calc.multiply(3, 4) == 12
        assert self.calc.multiply(-3, 4) == -12
        assert self.calc.multiply(-3, -4) == 12
        assert self.calc.multiply(0, 5) == 0
        assert self.calc.multiply(5, 0) == 0
    
    def test_divide(self):
        """Test division operations."""
        # TODO: Use Copilot to generate division test cases
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(15, 3) == 5
        assert self.calc.divide(-10, 2) == -5
        assert self.calc.divide(10, -2) == -5
        assert self.calc.divide(-10, -2) == 5
    
    def test_divide_by_zero(self):
        """Test division by zero raises ValueError."""
        # TODO: Use Copilot to generate exception test cases
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)
        
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(-5, 0)
    
    def test_power(self):
        """Test power operations."""
        # TODO: Use Copilot to generate power test cases
        assert self.calc.power(2, 3) == 8
        assert self.calc.power(5, 2) == 25
        assert self.calc.power(10, 0) == 1
        assert self.calc.power(2, -2) == 0.25
        assert self.calc.power(-2, 2) == 4
        assert self.calc.power(-2, 3) == -8
    
    def test_square_root(self):
        """Test square root operations."""
        # TODO: Use Copilot to generate square root test cases
        assert self.calc.square_root(4) == 2
        assert self.calc.square_root(9) == 3
        assert self.calc.square_root(16) == 4
        assert self.calc.square_root(0) == 0
        assert abs(self.calc.square_root(2) - 1.414213562373095) < 1e-10
    
    def test_square_root_negative(self):
        """Test square root of negative number raises ValueError."""
        # TODO: Use Copilot to generate negative square root test
        with pytest.raises(ValueError, match="Cannot calculate square root of negative number"):
            self.calc.square_root(-4)
        
        with pytest.raises(ValueError, match="Cannot calculate square root of negative number"):
            self.calc.square_root(-1)


class TestUtilityFunctions:
    """Test cases for utility functions."""
    
    def test_calculate_circle_area(self):
        """Test circle area calculation."""
        # TODO: Use Copilot to generate circle area test cases
        # Test with radius 1: area should be π
        assert abs(calculate_circle_area(1) - math.pi) < 1e-10
        
        # Test with radius 2: area should be 4π
        assert abs(calculate_circle_area(2) - 4 * math.pi) < 1e-10
        
        # Test with radius 0: area should be 0
        assert calculate_circle_area(0) == 0
        
        # Test with radius 5: area should be 25π
        assert abs(calculate_circle_area(5) - 25 * math.pi) < 1e-10
    
    def test_calculate_triangle_area(self):
        """Test triangle area calculation."""
        # TODO: Use Copilot to generate triangle area test cases
        assert calculate_triangle_area(10, 6) == 30
        assert calculate_triangle_area(5, 4) == 10
        assert calculate_triangle_area(0, 10) == 0
        assert calculate_triangle_area(10, 0) == 0
        assert calculate_triangle_area(7.5, 8) == 30
    
    def test_is_even(self):
        """Test even number checking."""
        # TODO: Use Copilot to generate even number test cases
        # Test even numbers
        assert is_even(2) == True
        assert is_even(4) == True
        assert is_even(0) == True
        assert is_even(-2) == True
        assert is_even(100) == True
        
        # Test odd numbers
        assert is_even(1) == False
        assert is_even(3) == False
        assert is_even(-1) == False
        assert is_even(99) == False
        assert is_even(101) == False


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calc = Calculator()
    
    def test_float_precision(self):
        """Test floating point precision in calculations."""
        # TODO: Use Copilot to generate floating point test cases
        result = self.calc.add(0.1, 0.2)
        expected = 0.3
        assert abs(result - expected) < 1e-10
        
        result = self.calc.multiply(0.1, 3)
        expected = 0.3
        assert abs(result - expected) < 1e-10
    
    def test_large_numbers(self):
        """Test calculations with large numbers."""
        # TODO: Use Copilot to generate large number test cases
        large_num1 = 1e15
        large_num2 = 2e15
        
        assert self.calc.add(large_num1, large_num2) == 3e15
        assert self.calc.multiply(1e10, 1e5) == 1e15
    
    def test_very_small_numbers(self):
        """Test calculations with very small numbers."""
        # TODO: Use Copilot to generate small number test cases
        small_num1 = 1e-10
        small_num2 = 2e-10
        
        result = self.calc.add(small_num1, small_num2)
        expected = 3e-10
        assert abs(result - expected) < 1e-15


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])