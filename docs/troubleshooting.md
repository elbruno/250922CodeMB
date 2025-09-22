# GitHub Copilot Troubleshooting Guide

This guide helps you troubleshoot common issues when working with GitHub Copilot.

## 🔧 Common Issues and Solutions

### 1. Copilot Not Providing Suggestions

**Symptoms:**
- No autocomplete suggestions appearing
- Copilot seems inactive
- Tab key not showing completions

**Solutions:**

1. **Check Copilot Status**
   - Look for Copilot icon in your IDE status bar
   - Ensure you're signed in to GitHub
   - Verify your Copilot subscription is active

2. **IDE-Specific Fixes**

   **VS Code:**
   ```
   - Cmd/Ctrl + Shift + P → "GitHub Copilot: Enable"
   - Check Extensions → GitHub Copilot is enabled
   - Restart VS Code
   ```

   **Visual Studio:**
   ```
   - Tools → Options → GitHub Copilot
   - Ensure "Enable GitHub Copilot" is checked
   - Restart Visual Studio
   ```

3. **Network Issues**
   - Check firewall settings
   - Verify proxy configuration
   - Test internet connectivity
   - See [Network Connectivity Analysis](network-connectivity-analysis.md) for detailed environment limitations

### 2. Poor Quality Suggestions

**Symptoms:**
- Suggestions don't match intent
- Code doesn't compile
- Logic is incorrect

**Solutions:**

1. **Improve Your Prompts**
   ```python
   # ❌ Vague
   # function
   
   # ✅ Specific
   # Create a function that validates email addresses using regex
   # Should return True for valid emails, False for invalid
   # Handle edge cases like empty strings and None values
   def validate_email_address(email: str) -> bool:
   ```

2. **Provide More Context**
   ```csharp
   // ❌ No context
   public class User
   
   // ✅ Rich context
   /// <summary>
   /// Represents a user in the blog system
   /// Includes authentication, profile information, and relationships
   /// </summary>
   public class User
   {
       // TODO: Add properties for Id, Email, Username, CreatedDate
       // Include navigation properties for Posts and Comments
   ```

3. **Break Down Complex Tasks**
   ```python
   # ❌ Too complex at once
   # Create a complete user management system
   
   # ✅ Step by step
   # Step 1: Create User model with basic properties
   class User:
       # TODO: Add id, email, username, created_date
   
   # Step 2: Add validation methods
   # TODO: Add email validation method
   
   # Step 3: Add user repository for database operations
   # TODO: Create UserRepository class
   ```

### 3. Copilot Suggests Outdated Patterns

**Symptoms:**
- Old-style code patterns
- Deprecated API usage
- Non-modern language features

**Solutions:**

1. **Guide Copilot to Modern Patterns**
   ```python
   # TODO: Use modern Python f-strings for formatting
   # TODO: Use type hints and dataclasses
   # TODO: Use asyncio for concurrent operations
   
   from dataclasses import dataclass
   from typing import List, Optional
   import asyncio
   ```

2. **Specify Framework Versions**
   ```csharp
   // Using .NET 8 and C# 12 features
   // TODO: Create a minimal API endpoint using new syntax
   // Use record types and pattern matching
   ```

3. **Reference Current Documentation**
   ```python
   # Following Python 3.12 best practices
   # Using match/case statements and improved error handling
   # TODO: Implement error handling with exception groups
   ```

### 4. Performance Issues

**Symptoms:**
- Slow suggestion generation
- IDE becomes unresponsive
- High CPU/memory usage

**Solutions:**

1. **Optimize IDE Settings**
   ```
   VS Code:
   - Reduce suggestion timeout
   - Disable other heavy extensions temporarily
   - Check available memory
   ```

2. **File Size Considerations**
   ```
   - Split large files into smaller modules
   - Focus on specific sections when working
   - Close unnecessary files
   ```

3. **Network Optimization**
   ```
   - Use stable internet connection
   - Avoid VPN if possible during development
   - Check for background downloads
   ```

### 5. Language-Specific Issues

#### Python Issues

**Problem:** Copilot suggests Python 2 syntax
```python
# ❌ Copilot might suggest
print "Hello World"

# ✅ Guide to Python 3
# Using Python 3.12 features
print("Hello World")
```

**Problem:** Missing imports
```python
# ✅ Be explicit about imports needed
# TODO: Create a data analysis function using pandas and matplotlib
# Import required libraries for data manipulation and visualization
import pandas as pd
import matplotlib.pyplot as plt
from typing import List, Dict
```

#### C# Issues

**Problem:** Copilot suggests .NET Framework patterns
```csharp
// ❌ Old pattern
public class Service
{
    public Service()
    {
        // Constructor injection
    }
}

// ✅ Guide to modern patterns
// Using .NET 8 and dependency injection
// TODO: Create service with constructor injection and ILogger
public class UserService
{
    private readonly IUserRepository _repository;
    private readonly ILogger<UserService> _logger;
```

**Problem:** Missing async/await
```csharp
// ✅ Be explicit about async requirements
// TODO: Create async method that calls external API
// Use HttpClient and proper cancellation token handling
public async Task<ApiResponse> GetUserDataAsync(int userId, CancellationToken cancellationToken = default)
```

## 🛠️ Debug Mode Techniques

### 1. Incremental Development

```python
# Start with method signature
def complex_algorithm(data: List[int]) -> Dict[str, float]:
    """
    Perform complex statistical analysis on integer data
    """
    
# Add basic structure
def complex_algorithm(data: List[int]) -> Dict[str, float]:
    """
    Perform complex statistical analysis on integer data
    """
    # TODO: Validate input data
    
    # TODO: Calculate basic statistics (mean, median, mode)
    
    # TODO: Calculate advanced metrics (std dev, variance)
    
    # TODO: Return structured results
```

### 2. Comment-Driven Development

```csharp
public class OrderProcessor
{
    // TODO: Process incoming order
    // 1. Validate order data
    // 2. Check inventory availability  
    // 3. Calculate pricing with discounts
    // 4. Update inventory
    // 5. Send confirmation email
    // 6. Return order confirmation
    
    public async Task<OrderResult> ProcessOrderAsync(Order order)
    {
        // Let Copilot fill in each step
    }
}
```

### 3. Test-First Approach

```python
# Write test first to guide Copilot
def test_password_validator():
    # TODO: Test that password validator requires:
    # - Minimum 8 characters
    # - At least one uppercase letter
    # - At least one lowercase letter  
    # - At least one number
    # - At least one special character
    
    assert validate_password("Password123!") == True
    assert validate_password("weak") == False
    
# Now implement the function
def validate_password(password: str) -> bool:
    # TODO: Implement password validation logic
```

## 🔍 Verification Strategies

### 1. Code Review Checklist

- [ ] Does the code compile/run?
- [ ] Are edge cases handled?
- [ ] Is error handling appropriate?
- [ ] Are resources properly disposed?
- [ ] Is the code efficient?
- [ ] Does it follow security best practices?

### 2. Testing Generated Code

```python
# Always test Copilot-generated functions
import pytest

def test_copilot_generated_function():
    # Test normal cases
    assert function(normal_input) == expected_output
    
    # Test edge cases
    assert function([]) == expected_empty_result
    assert function(None) raises ValueError
    
    # Test boundary conditions
    assert function(max_input) == expected_max_result
```

### 3. Performance Validation

```python
import time
import cProfile

# Profile Copilot-generated code
def profile_function():
    cProfile.run('your_function(test_data)')
    
# Benchmark against alternatives
def benchmark_approaches():
    # Test Copilot suggestion vs manual implementation
    pass
```

## 🌐 Network and Environment Limitations

### Understanding Connectivity Restrictions

When working in sandboxed or CI/CD environments (like GitHub Actions), you may encounter network limitations that affect external API calls, web scraping, or third-party integrations.

**Common Network Issues:**
- DNS resolution failures for external domains
- Blocked access to social media platforms
- Restricted access to certain cloud services
- Limited external API connectivity

**Workarounds:**
```python
# ✅ Use accessible services
import requests

# Instead of blocked APIs, use accessible ones
github_api = "https://api.github.com"  # ✅ Accessible
pypi_api = "https://pypi.org/pypi"     # ✅ Accessible

# ❌ Avoid blocked services in demos
# google_api = "https://api.google.com"  # Often blocked
# facebook_api = "https://graph.facebook.com"  # Often blocked
```

**Testing Network Connectivity:**
```python
# Use the included network diagnostic tools
python python-demos/basic/network_diagnostics.py
python python-demos/advanced/url_connectivity_test.py
```

See the [Network Connectivity Analysis](network-connectivity-analysis.md) for comprehensive details about which URLs are accessible in your environment.

## 📞 Getting Help

### 1. Community Resources

- **GitHub Copilot Discussions**: Share experiences and solutions
- **Stack Overflow**: Tag questions with `github-copilot`
- **GitHub Documentation**: Official troubleshooting guides

### 2. IDE-Specific Help

- **VS Code**: Check GitHub Copilot extension logs
- **Visual Studio**: Use diagnostic tools in Help menu
- **JetBrains**: Check plugin settings and logs

### 3. Debugging Steps

1. **Reproduce the issue consistently**
2. **Check extension/plugin versions**
3. **Review IDE logs and console output**
4. **Test with simple examples**
5. **Try different prompting strategies**

## 📝 Reporting Issues

When reporting Copilot issues:

1. **Provide context**: IDE version, Copilot version, OS
2. **Include examples**: Code that doesn't work as expected
3. **Describe expected behavior**: What should happen
4. **Add reproduction steps**: How to recreate the issue

---

**Remember**: Troubleshooting is part of the learning process. Each issue resolved makes you more effective with Copilot!