/*
 * GitHub Copilot Demo: String Utilities
 * =====================================
 * 
 * This class demonstrates string manipulation using GitHub Copilot.
 * Learn how to generate string processing functions with C# and LINQ.
 * 
 * Copilot Tips:
 * - Leverage LINQ for string operations
 * - Use string interpolation for clear examples
 * - Provide clear parameter validation
 */

using System;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;

namespace BasicDemos
{
    /// <summary>
    /// Static utility class for string manipulation operations
    /// </summary>
    public static class StringUtilities
    {
        /// <summary>
        /// Reverses a string
        /// </summary>
        /// <param name="input">String to reverse</param>
        /// <returns>Reversed string</returns>
        /// <example>
        /// ReverseString("hello") returns "olleh"
        /// </example>
        public static string ReverseString(string input)
        {
            // TODO: Use GitHub Copilot to implement string reversal
            // Hint: Use char array or LINQ
            if (string.IsNullOrEmpty(input))
                return input;
            
            return new string(input.Reverse().ToArray());
        }

        /// <summary>
        /// Counts the number of vowels in a string
        /// </summary>
        /// <param name="input">String to analyze</param>
        /// <returns>Number of vowels (a, e, i, o, u) in the string</returns>
        /// <example>
        /// CountVowels("hello world") returns 3
        /// </example>
        public static int CountVowels(string input)
        {
            // TODO: Use Copilot to count vowels (case-insensitive)
            // Hint: Use LINQ and Contains method
            if (string.IsNullOrEmpty(input))
                return 0;
            
            const string vowels = "aeiouAEIOU";
            return input.Count(c => vowels.Contains(c));
        }

        /// <summary>
        /// Checks if a string is a palindrome
        /// </summary>
        /// <param name="input">String to check</param>
        /// <returns>True if the string is a palindrome, false otherwise</returns>
        /// <example>
        /// IsPalindrome("racecar") returns true
        /// IsPalindrome("A man a plan a canal Panama") returns true
        /// </example>
        public static bool IsPalindrome(string input)
        {
            // TODO: Use Copilot to implement palindrome check
            // Hint: Remove spaces and punctuation, ignore case
            if (string.IsNullOrEmpty(input))
                return true;
            
            // Clean the string: remove non-alphanumeric characters and convert to lowercase
            string cleaned = Regex.Replace(input, @"[^a-zA-Z0-9]", "").ToLower();
            
            return cleaned == ReverseString(cleaned);
        }

        /// <summary>
        /// Capitalizes the first letter of each word in a string
        /// </summary>
        /// <param name="input">String to capitalize</param>
        /// <returns>String with each word capitalized</returns>
        /// <example>
        /// CapitalizeWords("hello world") returns "Hello World"
        /// </example>
        public static string CapitalizeWords(string input)
        {
            // TODO: Use Copilot to implement word capitalization
            // Hint: Use TextInfo.ToTitleCase or manual approach
            if (string.IsNullOrEmpty(input))
                return input;
            
            return string.Join(" ", input.Split(' ')
                .Select(word => string.IsNullOrEmpty(word) ? word :
                    char.ToUpper(word[0]) + word.Substring(1).ToLower()));
        }

        /// <summary>
        /// Counts the number of words in a string
        /// </summary>
        /// <param name="input">String to analyze</param>
        /// <returns>Number of words in the string</returns>
        /// <example>
        /// CountWords("This is a test") returns 4
        /// </example>
        public static int CountWords(string input)
        {
            // TODO: Use Copilot to count words
            // Hint: Split by spaces and filter empty entries
            if (string.IsNullOrWhiteSpace(input))
                return 0;
            
            return input.Split(new char[] { ' ', '\t', '\n', '\r' }, 
                StringSplitOptions.RemoveEmptyEntries).Length;
        }

        /// <summary>
        /// Removes duplicate characters from a string while preserving order
        /// </summary>
        /// <param name="input">String to process</param>
        /// <returns>String with duplicate characters removed</returns>
        /// <example>
        /// RemoveDuplicates("hello") returns "helo"
        /// </example>
        public static string RemoveDuplicates(string input)
        {
            // TODO: Use Copilot to remove duplicate characters
            // Hint: Use HashSet or LINQ Distinct
            if (string.IsNullOrEmpty(input))
                return input;
            
            var seen = new HashSet<char>();
            var result = new StringBuilder();
            
            foreach (char c in input)
            {
                if (seen.Add(c))
                {
                    result.Append(c);
                }
            }
            
            return result.ToString();
        }

        /// <summary>
        /// Finds the longest word in a string
        /// </summary>
        /// <param name="input">String to search</param>
        /// <returns>The longest word in the string</returns>
        /// <example>
        /// FindLongestWord("The quick brown fox") returns "quick"
        /// </example>
        public static string FindLongestWord(string input)
        {
            // TODO: Use Copilot to find the longest word
            // Hint: Split into words and use LINQ OrderBy
            if (string.IsNullOrWhiteSpace(input))
                return string.Empty;
            
            var words = input.Split(new char[] { ' ', '\t', '\n', '\r' }, 
                StringSplitOptions.RemoveEmptyEntries);
            
            return words.OrderByDescending(word => word.Length).FirstOrDefault() ?? string.Empty;
        }

        /// <summary>
        /// Encrypts text using Caesar cipher
        /// </summary>
        /// <param name="input">Text to encrypt</param>
        /// <param name="shift">Number of positions to shift (default: 3)</param>
        /// <returns>Encrypted text</returns>
        /// <example>
        /// EncryptCaesar("hello", 3) returns "khoor"
        /// </example>
        public static string EncryptCaesar(string input, int shift = 3)
        {
            // TODO: Use Copilot to implement Caesar cipher encryption
            // Hint: Shift letters while preserving case and non-alphabetic characters
            if (string.IsNullOrEmpty(input))
                return input;
            
            var result = new StringBuilder();
            
            foreach (char c in input)
            {
                if (char.IsLetter(c))
                {
                    char baseChar = char.IsUpper(c) ? 'A' : 'a';
                    int shifted = ((c - baseChar + shift) % 26 + 26) % 26;
                    result.Append((char)(baseChar + shifted));
                }
                else
                {
                    result.Append(c);
                }
            }
            
            return result.ToString();
        }

        /// <summary>
        /// Counts the frequency of each character in a string
        /// </summary>
        /// <param name="input">String to analyze</param>
        /// <returns>Dictionary with characters as keys and frequencies as values</returns>
        /// <example>
        /// CharacterFrequency("hello") returns {'h': 1, 'e': 1, 'l': 2, 'o': 1}
        /// </example>
        public static Dictionary<char, int> CharacterFrequency(string input)
        {
            // TODO: Use Copilot to create character frequency counter
            // Hint: Use LINQ GroupBy or Dictionary
            if (string.IsNullOrEmpty(input))
                return new Dictionary<char, int>();
            
            return input.GroupBy(c => c)
                       .ToDictionary(g => g.Key, g => g.Count());
        }

        /// <summary>
        /// Validates if a string is a valid email address
        /// </summary>
        /// <param name="email">Email address to validate</param>
        /// <returns>True if valid email format, false otherwise</returns>
        /// <example>
        /// IsValidEmail("test@example.com") returns true
        /// IsValidEmail("invalid-email") returns false
        /// </example>
        public static bool IsValidEmail(string email)
        {
            // TODO: Use Copilot to implement email validation
            // Hint: Use regular expression or built-in validation
            if (string.IsNullOrWhiteSpace(email))
                return false;
            
            try
            {
                var emailPattern = @"^[^@\s]+@[^@\s]+\.[^@\s]+$";
                return Regex.IsMatch(email, emailPattern, RegexOptions.IgnoreCase);
            }
            catch (RegexMatchTimeoutException)
            {
                return false;
            }
        }

        /// <summary>
        /// Converts a string to kebab-case (lowercase with hyphens)
        /// </summary>
        /// <param name="input">String to convert</param>
        /// <returns>Kebab-case formatted string</returns>
        /// <example>
        /// ToKebabCase("Hello World Test") returns "hello-world-test"
        /// </example>
        public static string ToKebabCase(string input)
        {
            // TODO: Use Copilot to implement kebab-case conversion
            // Hint: Replace spaces with hyphens and convert to lowercase
            if (string.IsNullOrEmpty(input))
                return input;
            
            return Regex.Replace(input, @"\s+", "-").ToLower();
        }

        /// <summary>
        /// Truncates a string to a specified length with ellipsis
        /// </summary>
        /// <param name="input">String to truncate</param>
        /// <param name="maxLength">Maximum length of the result</param>
        /// <returns>Truncated string with ellipsis if necessary</returns>
        /// <example>
        /// TruncateWithEllipsis("This is a long string", 10) returns "This is..."
        /// </example>
        public static string TruncateWithEllipsis(string input, int maxLength)
        {
            // TODO: Use Copilot to implement string truncation with ellipsis
            if (string.IsNullOrEmpty(input) || maxLength <= 0)
                return string.Empty;
            
            if (input.Length <= maxLength)
                return input;
            
            if (maxLength <= 3)
                return input.Substring(0, maxLength);
            
            return input.Substring(0, maxLength - 3) + "...";
        }
    }
}