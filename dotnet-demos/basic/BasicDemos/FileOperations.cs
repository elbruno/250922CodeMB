/*
 * GitHub Copilot Demo: File Operations
 * ====================================
 * 
 * This class demonstrates file handling operations using GitHub Copilot.
 * Learn how to generate robust file I/O code with proper error handling.
 * 
 * Copilot Tips:
 * - Use async/await for file operations when appropriate
 * - Handle common exceptions (FileNotFoundException, UnauthorizedAccessException)
 * - Use using statements for proper resource disposal
 */

using System;
using System.IO;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;

namespace BasicDemos
{
    /// <summary>
    /// Static utility class for file operations
    /// </summary>
    public static class FileOperations
    {
        /// <summary>
        /// Reads the contents of a text file
        /// </summary>
        /// <param name="filePath">Path to the file to read</param>
        /// <returns>Contents of the file as a string</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static string ReadTextFile(string filePath)
        {
            // TODO: Use GitHub Copilot to implement safe file reading
            // Hint: Use File.ReadAllText with exception handling
            try
            {
                return File.ReadAllText(filePath, Encoding.UTF8);
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"File not found: {filePath}");
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Writes content to a text file
        /// </summary>
        /// <param name="filePath">Path to the file to write</param>
        /// <param name="content">Content to write to the file</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void WriteTextFile(string filePath, string content)
        {
            // TODO: Use Copilot to implement safe file writing
            try
            {
                File.WriteAllText(filePath, content, Encoding.UTF8);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Appends content to a text file
        /// </summary>
        /// <param name="filePath">Path to the file to append to</param>
        /// <param name="content">Content to append</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void AppendToFile(string filePath, string content)
        {
            // TODO: Use Copilot to implement file appending
            try
            {
                File.AppendAllText(filePath, content, Encoding.UTF8);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Reads all lines from a text file
        /// </summary>
        /// <param name="filePath">Path to the file to read</param>
        /// <returns>Array of lines from the file</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        public static string[] ReadAllLines(string filePath)
        {
            // TODO: Use Copilot to read file lines
            try
            {
                return File.ReadAllLines(filePath, Encoding.UTF8);
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"File not found: {filePath}");
            }
        }

        /// <summary>
        /// Writes an array of lines to a text file
        /// </summary>
        /// <param name="filePath">Path to the file to write</param>
        /// <param name="lines">Lines to write to the file</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void WriteAllLines(string filePath, string[] lines)
        {
            // TODO: Use Copilot to write lines to file
            try
            {
                File.WriteAllLines(filePath, lines, Encoding.UTF8);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Asynchronously reads the contents of a text file
        /// </summary>
        /// <param name="filePath">Path to the file to read</param>
        /// <returns>Task containing the file contents as a string</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        public static async Task<string> ReadTextFileAsync(string filePath)
        {
            // TODO: Use Copilot to implement async file reading
            try
            {
                return await File.ReadAllTextAsync(filePath, Encoding.UTF8);
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"File not found: {filePath}");
            }
        }

        /// <summary>
        /// Asynchronously writes content to a text file
        /// </summary>
        /// <param name="filePath">Path to the file to write</param>
        /// <param name="content">Content to write to the file</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static async Task WriteTextFileAsync(string filePath, string content)
        {
            // TODO: Use Copilot to implement async file writing
            try
            {
                await File.WriteAllTextAsync(filePath, content, Encoding.UTF8);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Reads and deserializes a JSON file
        /// </summary>
        /// <typeparam name="T">Type to deserialize to</typeparam>
        /// <param name="filePath">Path to the JSON file</param>
        /// <returns>Deserialized object</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        /// <exception cref="JsonException">Thrown when the JSON is invalid</exception>
        public static T ReadJsonFile<T>(string filePath)
        {
            // TODO: Use Copilot to implement JSON file reading
            try
            {
                string jsonContent = File.ReadAllText(filePath, Encoding.UTF8);
                return JsonSerializer.Deserialize<T>(jsonContent) ?? 
                       throw new JsonException("Deserialization resulted in null");
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"JSON file not found: {filePath}");
            }
            catch (JsonException ex)
            {
                throw new JsonException($"Invalid JSON in {filePath}: {ex.Message}", ex);
            }
        }

        /// <summary>
        /// Serializes an object to JSON and writes it to a file
        /// </summary>
        /// <typeparam name="T">Type of object to serialize</typeparam>
        /// <param name="filePath">Path to the JSON file to write</param>
        /// <param name="data">Object to serialize and write</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void WriteJsonFile<T>(string filePath, T data)
        {
            // TODO: Use Copilot to implement JSON file writing with formatting
            try
            {
                var options = new JsonSerializerOptions
                {
                    WriteIndented = true
                };
                string jsonContent = JsonSerializer.Serialize(data, options);
                File.WriteAllText(filePath, jsonContent, Encoding.UTF8);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {filePath}");
            }
        }

        /// <summary>
        /// Checks if a file exists
        /// </summary>
        /// <param name="filePath">Path to check</param>
        /// <returns>True if file exists, false otherwise</returns>
        public static bool FileExists(string filePath)
        {
            // TODO: Use Copilot to implement file existence check
            return File.Exists(filePath);
        }

        /// <summary>
        /// Gets the size of a file in bytes
        /// </summary>
        /// <param name="filePath">Path to the file</param>
        /// <returns>File size in bytes</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        public static long GetFileSize(string filePath)
        {
            // TODO: Use Copilot to implement file size checking
            if (!File.Exists(filePath))
                throw new FileNotFoundException($"File not found: {filePath}");

            var fileInfo = new FileInfo(filePath);
            return fileInfo.Length;
        }

        /// <summary>
        /// Creates a directory if it doesn't exist
        /// </summary>
        /// <param name="directoryPath">Path of the directory to create</param>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void CreateDirectory(string directoryPath)
        {
            // TODO: Use Copilot to implement directory creation
            try
            {
                Directory.CreateDirectory(directoryPath);
            }
            catch (UnauthorizedAccessException)
            {
                throw new UnauthorizedAccessException($"Access denied: {directoryPath}");
            }
        }

        /// <summary>
        /// Lists all files in a directory with optional extension filter
        /// </summary>
        /// <param name="directoryPath">Path to the directory</param>
        /// <param name="extension">Optional file extension filter (e.g., "*.txt")</param>
        /// <returns>Array of file names in the directory</returns>
        /// <exception cref="DirectoryNotFoundException">Thrown when the directory doesn't exist</exception>
        public static string[] ListFilesInDirectory(string directoryPath, string extension = "*")
        {
            // TODO: Use Copilot to implement directory listing with optional extension filter
            if (!Directory.Exists(directoryPath))
                throw new DirectoryNotFoundException($"Directory not found: {directoryPath}");

            string searchPattern = extension.StartsWith("*.") ? extension : $"*.{extension.TrimStart('.')}";
            return Directory.GetFiles(directoryPath, searchPattern);
        }

        /// <summary>
        /// Copies a file from source to destination
        /// </summary>
        /// <param name="sourcePath">Path to the source file</param>
        /// <param name="destinationPath">Path to the destination file</param>
        /// <param name="overwrite">Whether to overwrite if destination exists</param>
        /// <exception cref="FileNotFoundException">Thrown when the source file doesn't exist</exception>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void CopyFile(string sourcePath, string destinationPath, bool overwrite = false)
        {
            // TODO: Use Copilot to implement file copying
            try
            {
                File.Copy(sourcePath, destinationPath, overwrite);
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"Source file not found: {sourcePath}");
            }
            catch (UnauthorizedAccessException ex)
            {
                throw new UnauthorizedAccessException($"Access denied: {ex.Message}", ex);
            }
        }

        /// <summary>
        /// Moves a file from source to destination
        /// </summary>
        /// <param name="sourcePath">Path to the source file</param>
        /// <param name="destinationPath">Path to the destination file</param>
        /// <exception cref="FileNotFoundException">Thrown when the source file doesn't exist</exception>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static void MoveFile(string sourcePath, string destinationPath)
        {
            // TODO: Use Copilot to implement file moving
            try
            {
                File.Move(sourcePath, destinationPath);
            }
            catch (FileNotFoundException)
            {
                throw new FileNotFoundException($"Source file not found: {sourcePath}");
            }
            catch (UnauthorizedAccessException ex)
            {
                throw new UnauthorizedAccessException($"Access denied: {ex.Message}", ex);
            }
        }

        /// <summary>
        /// Deletes a file if it exists
        /// </summary>
        /// <param name="filePath">Path to the file to delete</param>
        /// <returns>True if file was deleted, false if it didn't exist</returns>
        /// <exception cref="UnauthorizedAccessException">Thrown when access is denied</exception>
        public static bool DeleteFile(string filePath)
        {
            // TODO: Use Copilot to implement file deletion
            try
            {
                if (File.Exists(filePath))
                {
                    File.Delete(filePath);
                    return true;
                }
                return false;
            }
            catch (UnauthorizedAccessException ex)
            {
                throw new UnauthorizedAccessException($"Access denied: {ex.Message}", ex);
            }
        }

        /// <summary>
        /// Gets file information including creation time, modification time, and size
        /// </summary>
        /// <param name="filePath">Path to the file</param>
        /// <returns>FileInfo object with file details</returns>
        /// <exception cref="FileNotFoundException">Thrown when the file doesn't exist</exception>
        public static FileInfo GetFileInfo(string filePath)
        {
            // TODO: Use Copilot to implement file info retrieval
            if (!File.Exists(filePath))
                throw new FileNotFoundException($"File not found: {filePath}");

            return new FileInfo(filePath);
        }
    }
}