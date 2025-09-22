/*
 * GitHub Copilot Demo: Basic C# Console Application
 * ==================================================
 * 
 * This is the main entry point for the basic C# demos.
 * It demonstrates various GitHub Copilot capabilities in C#.
 * 
 * Copilot Tips:
 * - Use XML documentation comments for better suggestions
 * - Write clear method names and parameter names
 * - Provide context through comments
 */

using System;
using System.IO;

namespace BasicDemos
{
    /// <summary>
    /// Main program class for demonstrating GitHub Copilot with C#
    /// </summary>
    class Program
    {
        /// <summary>
        /// Main entry point of the application
        /// </summary>
        /// <param name="args">Command line arguments</param>
        static void Main(string[] args)
        {
            Console.WriteLine("=== GitHub Copilot C# Basic Demos ===\n");

            // Demo Calculator class
            DemoCalculator();
            
            // Demo String Utilities
            DemoStringUtilities();
            
            // Demo Data Structures
            DemoDataStructures();
            
            // Demo File Operations
            DemoFileOperations();

            Console.WriteLine("\n=== All demos completed successfully! ===");
            Console.WriteLine("Press any key to exit...");
            Console.ReadKey();
        }

        /// <summary>
        /// Demonstrates the Calculator class functionality
        /// </summary>
        static void DemoCalculator()
        {
            Console.WriteLine("--- Calculator Demo ---");
            
            var calculator = new Calculator();
            
            // TODO: Use GitHub Copilot to suggest these calculations
            Console.WriteLine($"Addition: 10 + 5 = {calculator.Add(10, 5)}");
            Console.WriteLine($"Subtraction: 10 - 5 = {calculator.Subtract(10, 5)}");
            Console.WriteLine($"Multiplication: 10 * 5 = {calculator.Multiply(10, 5)}");
            Console.WriteLine($"Division: 10 / 5 = {calculator.Divide(10, 5)}");
            Console.WriteLine($"Power: 2^3 = {calculator.Power(2, 3)}");
            Console.WriteLine($"Square root: √16 = {calculator.SquareRoot(16)}");
            
            Console.WriteLine();
        }

        /// <summary>
        /// Demonstrates string utility functions
        /// </summary>
        static void DemoStringUtilities()
        {
            Console.WriteLine("--- String Utilities Demo ---");
            
            string testString = "Hello World";
            
            // TODO: Use Copilot to suggest string manipulation calls
            Console.WriteLine($"Original: '{testString}'");
            Console.WriteLine($"Reversed: '{StringUtilities.ReverseString(testString)}'");
            Console.WriteLine($"Vowel count: {StringUtilities.CountVowels(testString)}");
            Console.WriteLine($"Is palindrome: {StringUtilities.IsPalindrome("racecar")}");
            Console.WriteLine($"Word count: {StringUtilities.CountWords(testString)}");
            
            Console.WriteLine();
        }

        /// <summary>
        /// Demonstrates data structure implementations
        /// </summary>
        static void DemoDataStructures()
        {
            Console.WriteLine("--- Data Structures Demo ---");
            
            // TODO: Use Copilot to suggest data structure usage
            var stack = new SimpleStack<int>();
            stack.Push(1);
            stack.Push(2);
            stack.Push(3);
            
            Console.WriteLine($"Stack size: {stack.Count}");
            Console.WriteLine($"Top element: {stack.Peek()}");
            Console.WriteLine($"Popped: {stack.Pop()}");
            Console.WriteLine($"Stack size after pop: {stack.Count}");
            
            Console.WriteLine();
        }

        /// <summary>
        /// Demonstrates file operation capabilities
        /// </summary>
        static void DemoFileOperations()
        {
            Console.WriteLine("--- File Operations Demo ---");
            
            // TODO: Use Copilot to suggest file operations
            string tempPath = Path.GetTempPath();
            string demoFile = Path.Combine(tempPath, "copilot_demo.txt");
            string content = "Hello from GitHub Copilot C# demo!";
            
            // Write and read file
            FileOperations.WriteTextFile(demoFile, content);
            string readContent = FileOperations.ReadTextFile(demoFile);
            
            Console.WriteLine($"Wrote to temp file: {demoFile}");
            Console.WriteLine($"Read content: '{readContent}'");
            
            // Clean up
            if (File.Exists(demoFile))
            {
                File.Delete(demoFile);
                Console.WriteLine("Temp file cleaned up.");
            }
            
            Console.WriteLine();
        }
    }
}
