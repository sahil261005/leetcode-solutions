# Contributing to LeetCode Solutions

Thank you for your interest in contributing! This document provides guidelines and suggestions for contributing to this repository.

## 🎯 Good First Issues

If you're new to open source or this repository, here are some great ways to get started:

### 1. Documentation Improvements
- **Add Problem Headers**: Add a comment block at the top of solution files with:
  ```python
  """
  LeetCode Problem #XXX: Problem Name
  Difficulty: Easy/Medium/Hard
  Link: https://leetcode.com/problems/problem-name/
  
  Problem Description:
  [Brief description of the problem]
  
  Approach:
  [Explanation of the solution approach]
  
  Time Complexity: O(?)
  Space Complexity: O(?)
  """
  ```

- **Fix Typos**: Look for spelling errors in file names and code comments

### 2. Code Quality Improvements
- **Add Comments**: Explain complex algorithms or non-obvious logic
- **Format Code**: Ensure consistent code formatting
- **Add Type Hints**: Add Python type hints where missing
- **Code Optimization**: Suggest more efficient solutions

### 3. Repository Organization
- **Fix File Names**: Standardize naming conventions:
  - Use lowercase with hyphens: `problem-name.py`
  - Or use snake_case: `problem_name.py`
  - Ensure proper file extensions (`.py`, `.js`, `.sql`)
  
- **Create Directory Structure**: Help organize files into:
  ```
  /python
    /easy
    /medium
    /hard
  /javascript
  /sql
  ```

### 4. Add New Solutions
- Solve a new LeetCode problem
- Implement an alternative solution approach
- Add solutions in different languages

### 5. Testing & Validation
- Add test cases to solution files
- Create unit tests
- Verify solutions work on LeetCode

## 📝 Contribution Process

### Step 1: Fork and Clone
```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR-USERNAME/leetcode-solutions.git
cd leetcode-solutions
```

### Step 2: Create a Branch
```bash
# Create a new branch for your changes
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `docs/add-problem-descriptions`
- `fix/filename-typos`
- `feat/add-binary-search-solution`
- `refactor/organize-by-topic`

### Step 3: Make Your Changes

Follow these guidelines:

#### For Python Solutions
```python
"""
LeetCode #XXX: Problem Name
Difficulty: Medium
"""

from typing import List

class Solution:
    def functionName(self, param: List[int]) -> int:
        """
        Brief description of approach
        
        Time: O(n)
        Space: O(1)
        """
        # Implementation with comments
        pass
```

#### For JavaScript Solutions
```javascript
/**
 * LeetCode #XXX: Problem Name
 * Difficulty: Easy
 * 
 * @param {number[]} nums
 * @return {number}
 */
var functionName = function(nums) {
    // Implementation with comments
};
```

#### For SQL Solutions
```sql
-- LeetCode #XXX: Problem Name
-- Difficulty: Medium

SELECT ...
FROM ...
WHERE ...;
```

### Step 4: Test Your Changes
- Verify your solution works on LeetCode
- Check for syntax errors
- Ensure code follows existing style

### Step 5: Commit Your Changes
```bash
# Add your changes
git add .

# Commit with a descriptive message
git commit -m "Add: LeetCode #XXX - Problem Name solution"
```

Commit message format:
- `Add: [Problem description]` - New solution
- `Fix: [What was fixed]` - Bug fixes
- `Docs: [What was documented]` - Documentation
- `Refactor: [What was refactored]` - Code improvements
- `Style: [What was styled]` - Formatting changes

### Step 6: Push and Create PR
```bash
# Push to your fork
git push origin feature/your-feature-name
```

Then:
1. Go to your fork on GitHub
2. Click "New Pull Request"
3. Fill in the PR template with:
   - Description of changes
   - Problem number and name (if applicable)
   - Any relevant notes

## 🎨 Style Guidelines

### Python
- Follow PEP 8 style guide
- Use 4 spaces for indentation
- Use type hints where appropriate
- Add docstrings for functions

### JavaScript
- Use camelCase for variables and functions
- Use const/let instead of var
- Add JSDoc comments for functions

### SQL
- Use uppercase for SQL keywords
- Use meaningful table/column aliases
- Format queries for readability

## ✅ Checklist Before Submitting

- [ ] Code follows the repository's style guidelines
- [ ] Solution has been tested on LeetCode
- [ ] Added problem header with number, title, difficulty
- [ ] Added comments explaining the approach
- [ ] Included time and space complexity
- [ ] File name is descriptive and properly formatted
- [ ] No syntax errors or warnings
- [ ] README updated if adding new categories/languages

## 💡 Need Help?

- Check the `examples/` directory for well-documented solution examples
- Use templates from `.github/templates/` as starting points
- Check existing solutions for reference
- Look at closed PRs for inspiration
- Open an issue if you're stuck
- Ask questions in your PR

## 🏆 Recognition

Contributors will be recognized for their efforts! Every contribution, no matter how small, is valuable.

## 📞 Questions?

If you have questions about contributing, feel free to:
- Open an issue
- Ask in your PR
- Review existing issues and PRs

Thank you for contributing to LeetCode Solutions! 🎉
