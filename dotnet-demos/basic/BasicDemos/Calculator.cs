/*
 * GitHub Copilot Demo: Calculator Class
 * ====================================
 * 
 * This class demonstrates basic arithmetic operations using GitHub Copilot.
 * Practice prompting Copilot to generate mathematical functions.
 * 
 * Copilot Tips:
 * - Use XML documentation for better context
 * - Write descriptive method names
 * - Provide parameter validation examples
 */

using System;

namespace BasicDemos
{
    /// <summary>
    /// A simple calculator class for basic arithmetic operations
    /// </summary>
    public class Calculator
    {
        /// <summary>
        /// Adds two numbers together
        /// </summary>
        /// <param name="a">First number</param>
        /// <param name="b">Second number</param>
        /// <returns>Sum of a and b</returns>
        /// <example>
        /// var calc = new Calculator();
        /// double result = calc.Add(5, 3); // returns 8
        /// </example>
        public double Add(double a, double b)
        {
            // Return the sum of a and b
            return a + b;
        }

        /// <summary>
        /// Subtracts the second number from the first
        /// </summary>
        /// <param name="a">Number to subtract from</param>
        /// <param name="b">Number to subtract</param>
        /// <returns>Difference of a and b</returns>
        public double Subtract(double a, double b)
        {
            // TODO: Use Copilot to generate subtraction implementation
            return a - b;
        }

        /// <summary>
        /// Multiplies two numbers
        /// </summary>
        /// <param name="a">First number</param>
        /// <param name="b">Second number</param>
        /// <returns>Product of a and b</returns>
        public double Multiply(double a, double b)
        {
            // TODO: Use Copilot to generate multiplication implementation
            return a * b;
        }

        public double Divide(double a, double b)
        {
            // Use Copilot to generate division with error handling
            // Checking for zero division
            if (b == 0)
                throw new ArgumentException("Divisor cannot be zero", nameof(b));

            return a / b;
        }

        /// <summary>
        /// Calculates the power of a number
        /// </summary>
        /// <param name="baseNumber">Base number</param>
        /// 
        /// 
        /// <param name="exponent">Exponent</param>
        /// <returns>Base raised to the power of exponent</returns>
        public double Power(double baseNumber, double exponent)
        {
            // TODO: Use Copilot to implement power function
            // Hint: Use Math.Pow
            return Math.Pow(baseNumber, exponent);
        }

        /// <summary>
        /// Calculates the square root of a number
        /// </summary>
        /// <param name="number">Number to find square root of</param>
        /// <returns>Square root of the number</returns>
        /// <exception cref="ArgumentException">Thrown when number is negative</exception>
        public double SquareRoot(double number)
        {
            // TODO: Use Copilot to implement square root with validation
            if (number < 0)
                throw new ArgumentException("Cannot calculate square root of negative number", nameof(number));

            return Math.Sqrt(number);
        }

        /// <summary>
        /// Calculates the factorial of a non-negative integer
        /// </summary>
        /// <param name="n">Non-negative integer</param>
        /// <returns>Factorial of n</returns>
        /// <exception cref="ArgumentException">Thrown when n is negative</exception>
        public long Factorial(int n)
        {
            // TODO: Use Copilot to implement factorial calculation
            // Hint: Use recursion or iterative approach
            if (n < 0)
                throw new ArgumentException("Cannot calculate factorial of negative number", nameof(n));

            if (n == 0 || n == 1)
                return 1;

            long result = 1;
            for (int i = 2; i <= n; i++)
            {
                result *= i;
            }

            return result;
        }

        /// <summary>
        /// Calculates the percentage of a value
        /// </summary>
        /// <param name="value">The value</param>
        /// <param name="percentage">The percentage to calculate</param>
        /// <returns>The percentage of the value</returns>
        /// <example>
        /// CalculatePercentage(100, 15) returns 15 (15% of 100)
        /// </example>
        public double CalculatePercentage(double value, double percentage)
        {
            // TODO: Use Copilot to implement percentage calculation
            return (value * percentage) / 100;
        }

        /// <summary>
        /// Calculates the greatest common divisor of two integers
        /// </summary>
        /// <param name="a">First integer</param>
        /// <param name="b">Second integer</param>
        /// <returns>Greatest common divisor</returns>
        public int GreatestCommonDivisor(int a, int b)
        {
            // TODO: Use Copilot to implement GCD using Euclidean algorithm
            a = Math.Abs(a);
            b = Math.Abs(b);

            while (b != 0)
            {
                int temp = b;
                b = a % b;
                a = temp;
            }

            return a;
        }

        /// <summary>
        /// Checks if a number is prime
        /// </summary>
        /// <param name="number">Number to check</param>
        /// <returns>True if the number is prime, false otherwise</returns>
        public bool IsPrime(int number)
        {
            // TODO: Use Copilot to implement prime number checking
            if (number < 2)
                return false;

            if (number == 2)
                return true;

            if (number % 2 == 0)
                return false;

            for (int i = 3; i * i <= number; i += 2)
            {
                if (number % i == 0)
                    return false;
            }

            return true;
        }

        /// <summary>
        /// Calculates the area of a circle given its radius
        /// </summary>
        /// <param name="radius">Radius of the circle</param>
        /// <returns>Area of the circle</returns>
        /// <exception cref="ArgumentException">Thrown when radius is negative</exception>
        public double CalculateCircleArea(double radius)
        {
            // TODO: Use Copilot to implement circle area calculation
            // Formula: π * r²
            if (radius < 0)
                throw new ArgumentException("Radius cannot be negative", nameof(radius));

            return Math.PI * radius * radius;
        }

        /// <summary>
        /// Calculates the area of a triangle
        /// </summary>
        /// <param name="baseLength">Base of the triangle</param>
        /// <param name="height">Height of the triangle</param>
        /// <returns>Area of the triangle</returns>
        /// <exception cref="ArgumentException">Thrown when base or height is negative</exception>
        public double CalculateTriangleArea(double baseLength, double height)
        {
            // TODO: Use Copilot to implement triangle area calculation
            // Formula: (base * height) / 2
            if (baseLength < 0)
                throw new ArgumentException("Base cannot be negative", nameof(baseLength));
            if (height < 0)
                throw new ArgumentException("Height cannot be negative", nameof(height));

            return (baseLength * height) / 2;
        }
    }
}