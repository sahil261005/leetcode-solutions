# 🎯 Good First Issues

Welcome! This document lists specific issues that are great for first-time contributors. Pick one that interests you and help improve the repository!

## 📝 Documentation Issues

### Issue #1: Add Problem Headers to Existing Solutions
**Difficulty**: ⭐ Easy  
**Time**: 5-10 minutes per file  
**Good for**: Learning repository structure

Many solution files lack proper headers. Add a header comment block to any solution file following this format:

```python
"""
LeetCode #XXX: Problem Name
Difficulty: Easy/Medium/Hard
Link: https://leetcode.com/problems/problem-name/

Time Complexity: O(?)
Space Complexity: O(?)
"""
```

**Files that need headers**: Most files in the root directory

---

### Issue #2: Fix Filename Typos
**Difficulty**: ⭐ Easy  
**Time**: 2-5 minutes per file  
**Good for**: Quick contribution

Several files have typos in their names. Rename them to fix the spelling:

- `ALl anagrams in a string` → `all_anagrams_in_a_string.py`
- `MIssing number.py` → `missing_number.py`
- `plaindrome numbers` → `palindrome_numbers.py`
- `TRriangle` → `triangle.py`
- `Kadanes algorithm` → `kadanes_algorithm.py`
- `BInary_tree_rightside_view` → `binary_tree_rightside_view.py`
- `Permuations` → `permutations.py`
- `furthest_buildinh_u can reach` → `furthest_building_you_can_reach.py`
- `seprate black balls and white balls` → `separate_black_white_balls.py`
- `word serach.py` → `word_search.py`
- And many more...

**Note**: When renaming, also add proper file extensions (`.py`, `.js`, `.sql`)

---

### Issue #3: Add Missing File Extensions
**Difficulty**: ⭐ Easy  
**Time**: 1-2 minutes per file  
**Good for**: Understanding file types

Many files are missing extensions. Add appropriate extensions:
- Python files: `.py`
- JavaScript files: `.js`
- SQL files: `.sql`

**How to identify**: Use `file` command or check the file content

---

### Issue #4: Create Problem Categories Index
**Difficulty**: ⭐⭐ Medium  
**Time**: 30-60 minutes  
**Good for**: Organizing and documenting

Create an `INDEX.md` file that lists all problems organized by:
- Category (Arrays, Trees, Dynamic Programming, etc.)
- Difficulty (Easy, Medium, Hard)
- Language (Python, JavaScript, SQL)

Example structure:
```markdown
## Arrays
### Easy
- [Two Sum](./two_sum.py) - LeetCode #1
- [Missing Number](./missing_number.py) - LeetCode #268

### Medium
- [3Sum](./3sum.py) - LeetCode #15
```

---

## 🏗️ Organization Issues

### Issue #5: Create Directory Structure
**Difficulty**: ⭐⭐⭐ Medium  
**Time**: 1-2 hours  
**Good for**: Major contribution

Organize solutions into a proper directory structure:

```
/python/
  /easy/
  /medium/
  /hard/
/javascript/
/sql/
/examples/
```

Move existing files into appropriate directories and update any references.

---

### Issue #6: Standardize File Naming
**Difficulty**: ⭐⭐ Medium  
**Time**: 1-2 hours  
**Good for**: Improving consistency

Choose and implement a consistent naming convention for all files:
- Option A: `kebab-case.py` (e.g., `two-sum.py`)
- Option B: `snake_case.py` (e.g., `two_sum.py`)

Rename all files to follow the chosen convention.

---

## 💻 Code Quality Issues

### Issue #7: Add Type Hints to Python Solutions
**Difficulty**: ⭐⭐ Medium  
**Time**: 5-10 minutes per file  
**Good for**: Learning Python type hints

Add type hints to Python functions that are missing them:

```python
# Before
def twoSum(self, nums, target):
    pass

# After
def twoSum(self, nums: List[int], target: int) -> List[int]:
    pass
```

---

### Issue #8: Add Inline Comments
**Difficulty**: ⭐⭐ Medium  
**Time**: 10-15 minutes per file  
**Good for**: Understanding algorithms

Add helpful comments to complex algorithms:

```python
# Use two pointers to find pairs
left, right = 0, len(nums) - 1

while left < right:
    # Calculate current sum
    current_sum = nums[left] + nums[right]
```

---

### Issue #9: Add Test Cases
**Difficulty**: ⭐⭐⭐ Medium  
**Time**: 15-20 minutes per file  
**Good for**: Testing and validation

Add test cases to solution files following the example in `examples/two-sum-example.py`:

```python
if __name__ == "__main__":
    solution = Solution()
    
    # Test case 1
    result = solution.methodName([1, 2, 3])
    assert result == expected
    print("Test 1 passed ✓")
```

---

### Issue #10: Document Time and Space Complexity
**Difficulty**: ⭐⭐ Medium  
**Time**: 5-10 minutes per file  
**Good for**: Algorithm analysis

Add complexity analysis to solutions:

```python
"""
Time Complexity: O(n) - single pass through array
Space Complexity: O(n) - hash map storage

Where n is the length of the input array
"""
```

---

## 🆕 New Solution Issues

### Issue #11: Add Alternative Solutions
**Difficulty**: ⭐⭐⭐ Medium to Hard  
**Time**: 30-60 minutes  
**Good for**: Problem solving

For existing problems, add alternative solution approaches:
- Brute force vs optimized
- Iterative vs recursive
- Different algorithmic approaches

---

### Issue #12: Solve New Problems
**Difficulty**: ⭐⭐⭐ Medium to Hard  
**Time**: 30+ minutes  
**Good for**: Contributing new content

Solve new LeetCode problems and add them to the repository. Use the templates in `.github/templates/` and follow the example in `examples/`.

Popular problems to add:
- Valid Parentheses (#20)
- Merge Two Sorted Lists (#21)
- Maximum Subarray (#53)
- Plus One (#66)
- And many more...

---

## 🧪 Testing Issues

### Issue #13: Create Test Suite
**Difficulty**: ⭐⭐⭐⭐ Hard  
**Time**: 2-3 hours  
**Good for**: Advanced contribution

Create a pytest or unittest framework to test all Python solutions automatically.

---

## 📋 How to Claim an Issue

1. **Choose an issue** from the list above
2. **Comment on this document** or open a new issue saying "I'd like to work on Issue #X"
3. **Fork the repository** and create a branch
4. **Work on the issue** following the contributing guidelines
5. **Submit a PR** when ready

## 🎉 Tips for Success

- Start with ⭐ Easy issues to get familiar with the workflow
- Use the templates and examples provided
- Ask for help if you get stuck
- Review the CONTRIBUTING.md for detailed guidelines
- Check that your changes follow the existing style

## 📞 Questions?

If you have questions about any of these issues:
- Open a discussion
- Comment on the issue
- Ask in your PR

**Happy Contributing! 🚀**
