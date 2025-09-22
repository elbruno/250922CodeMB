"""
GitHub Copilot Demo: File Operations
===================================

This module demonstrates file handling operations using GitHub Copilot.
Learn how to generate robust file I/O code with proper error handling.

Copilot Tips:
- Use context managers (with statements) for file operations
- Handle common exceptions (FileNotFoundError, PermissionError)
- Provide clear function documentation
"""

import os
import json
import csv
from typing import List, Dict, Any, Optional
from pathlib import Path


def read_text_file(filepath: str) -> str:
    """Read the contents of a text file.
    
    Args:
        filepath: Path to the file to read
        
    Returns:
        Contents of the file as a string
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        PermissionError: If permission is denied
    """
    # TODO: Use GitHub Copilot to implement safe file reading
    # Hint: Use with statement and handle exceptions
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")


def write_text_file(filepath: str, content: str) -> None:
    """Write content to a text file.
    
    Args:
        filepath: Path to the file to write
        content: Content to write to the file
        
    Raises:
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to implement safe file writing
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")


def append_to_file(filepath: str, content: str) -> None:
    """Append content to a text file.
    
    Args:
        filepath: Path to the file to append to
        content: Content to append
        
    Raises:
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to implement file appending
    try:
        with open(filepath, 'a', encoding='utf-8') as file:
            file.write(content)
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")


def read_lines(filepath: str) -> List[str]:
    """Read all lines from a text file.
    
    Args:
        filepath: Path to the file to read
        
    Returns:
        List of lines from the file (with newlines stripped)
        
    Raises:
        FileNotFoundError: If the file doesn't exist
    """
    # TODO: Use Copilot to read file lines into a list
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return [line.rstrip('\n') for line in file]
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")


def write_lines(filepath: str, lines: List[str]) -> None:
    """Write a list of lines to a text file.
    
    Args:
        filepath: Path to the file to write
        lines: List of lines to write
        
    Raises:
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to write lines to file
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            for line in lines:
                file.write(line + '\n')
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")


def read_json_file(filepath: str) -> Dict[str, Any]:
    """Read and parse a JSON file.
    
    Args:
        filepath: Path to the JSON file
        
    Returns:
        Parsed JSON data as a dictionary
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        json.JSONDecodeError: If the file contains invalid JSON
    """
    # TODO: Use Copilot to implement JSON file reading
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"JSON file not found: {filepath}")
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON in {filepath}: {e.msg}", e.doc, e.pos)


def write_json_file(filepath: str, data: Dict[str, Any]) -> None:
    """Write data to a JSON file.
    
    Args:
        filepath: Path to the JSON file to write
        data: Dictionary to write as JSON
        
    Raises:
        PermissionError: If permission is denied
        TypeError: If data is not JSON serializable
    """
    # TODO: Use Copilot to implement JSON file writing with formatting
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")
    except TypeError as e:
        raise TypeError(f"Data not JSON serializable: {e}")


def read_csv_file(filepath: str) -> List[Dict[str, str]]:
    """Read a CSV file and return as list of dictionaries.
    
    Args:
        filepath: Path to the CSV file
        
    Returns:
        List of dictionaries representing CSV rows
        
    Raises:
        FileNotFoundError: If the file doesn't exist
    """
    # TODO: Use Copilot to implement CSV reading
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {filepath}")


def write_csv_file(filepath: str, data: List[Dict[str, str]], fieldnames: List[str]) -> None:
    """Write data to a CSV file.
    
    Args:
        filepath: Path to the CSV file to write
        data: List of dictionaries to write as CSV rows
        fieldnames: List of field names for the CSV header
        
    Raises:
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to implement CSV writing
    try:
        with open(filepath, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    except PermissionError:
        raise PermissionError(f"Permission denied: {filepath}")


def file_exists(filepath: str) -> bool:
    """Check if a file exists.
    
    Args:
        filepath: Path to check
        
    Returns:
        True if file exists, False otherwise
    """
    # TODO: Use Copilot to implement file existence check
    return os.path.exists(filepath)


def get_file_size(filepath: str) -> int:
    """Get the size of a file in bytes.
    
    Args:
        filepath: Path to the file
        
    Returns:
        File size in bytes
        
    Raises:
        FileNotFoundError: If the file doesn't exist
    """
    # TODO: Use Copilot to implement file size checking
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def create_directory(directory_path: str) -> None:
    """Create a directory if it doesn't exist.
    
    Args:
        directory_path: Path of the directory to create
        
    Raises:
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to implement directory creation
    try:
        os.makedirs(directory_path, exist_ok=True)
    except PermissionError:
        raise PermissionError(f"Permission denied: {directory_path}")


def list_files_in_directory(directory_path: str, extension: Optional[str] = None) -> List[str]:
    """List all files in a directory.
    
    Args:
        directory_path: Path to the directory
        extension: Optional file extension filter (e.g., '.txt')
        
    Returns:
        List of file names in the directory
        
    Raises:
        FileNotFoundError: If the directory doesn't exist
    """
    # TODO: Use Copilot to implement directory listing with optional extension filter
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")
    
    files = []
    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        if os.path.isfile(filepath):
            if extension is None or filename.endswith(extension):
                files.append(filename)
    
    return files


def copy_file(source: str, destination: str) -> None:
    """Copy a file from source to destination.
    
    Args:
        source: Path to the source file
        destination: Path to the destination file
        
    Raises:
        FileNotFoundError: If the source file doesn't exist
        PermissionError: If permission is denied
    """
    # TODO: Use Copilot to implement file copying
    try:
        with open(source, 'rb') as src_file:
            with open(destination, 'wb') as dst_file:
                dst_file.write(src_file.read())
    except FileNotFoundError:
        raise FileNotFoundError(f"Source file not found: {source}")
    except PermissionError as e:
        raise PermissionError(f"Permission denied: {e}")


if __name__ == "__main__":
    # Demo the file operations
    print("=== GitHub Copilot File Operations Demo ===")
    
    # Create a temporary directory for demos
    demo_dir = "/tmp/copilot_file_demo"
    create_directory(demo_dir)
    print(f"Created demo directory: {demo_dir}")
    
    # Text file operations
    text_file = os.path.join(demo_dir, "sample.txt")
    sample_text = "Hello, GitHub Copilot!\nThis is a test file.\nGenerated with AI assistance."
    
    write_text_file(text_file, sample_text)
    print(f"\nWrote text to: {text_file}")
    
    read_content = read_text_file(text_file)
    print(f"Read content: {repr(read_content)}")
    
    append_to_file(text_file, "\nAppended line!")
    updated_content = read_text_file(text_file)
    print(f"After append: {repr(updated_content)}")
    
    # JSON file operations
    json_file = os.path.join(demo_dir, "sample.json")
    sample_data = {
        "name": "GitHub Copilot Demo",
        "version": "1.0",
        "features": ["code generation", "autocomplete", "documentation"],
        "active": True
    }
    
    write_json_file(json_file, sample_data)
    print(f"\nWrote JSON to: {json_file}")
    
    read_json_data = read_json_file(json_file)
    print(f"Read JSON: {read_json_data}")
    
    # CSV file operations
    csv_file = os.path.join(demo_dir, "sample.csv")
    csv_data = [
        {"name": "Alice", "age": "30", "city": "New York"},
        {"name": "Bob", "age": "25", "city": "San Francisco"},
        {"name": "Charlie", "age": "35", "city": "Chicago"}
    ]
    fieldnames = ["name", "age", "city"]
    
    write_csv_file(csv_file, csv_data, fieldnames)
    print(f"\nWrote CSV to: {csv_file}")
    
    read_csv_data = read_csv_file(csv_file)
    print(f"Read CSV: {read_csv_data}")
    
    # File utilities
    print(f"\nFile exists check: {file_exists(text_file)}")
    print(f"File size: {get_file_size(text_file)} bytes")
    
    files_in_dir = list_files_in_directory(demo_dir)
    print(f"Files in directory: {files_in_dir}")
    
    txt_files = list_files_in_directory(demo_dir, '.txt')
    print(f"Text files only: {txt_files}")
    
    print(f"\nDemo completed successfully!")