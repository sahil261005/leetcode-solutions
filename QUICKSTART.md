# 🚀 Quick Start Guide

Welcome to your first open source contribution! This guide will walk you through making your first pull request (PR) to this repository.

## 📚 What You'll Learn

By the end of this guide, you'll know how to:
- Fork a repository
- Make changes to code
- Create a pull request
- Contribute to open source

## ⏱️ Time Required

15-30 minutes for your first contribution

## 🛠️ Prerequisites

- A GitHub account ([Sign up here](https://github.com/join))
- Git installed on your computer ([Download here](https://git-scm.com/downloads))
- A text editor (VS Code, Sublime Text, Notepad++, etc.)

## 📖 Step-by-Step Instructions

### Step 1: Fork the Repository

1. Go to https://github.com/sahil261005/leetcode-solutions
2. Click the **"Fork"** button in the top-right corner
3. This creates a copy of the repository in your GitHub account

### Step 2: Clone Your Fork

Open your terminal/command prompt and run:

```bash
# Replace YOUR-USERNAME with your GitHub username
git clone https://github.com/YOUR-USERNAME/leetcode-solutions.git
cd leetcode-solutions
```

### Step 3: Create a New Branch

```bash
# Create and switch to a new branch
git checkout -b my-first-contribution
```

Branch naming suggestions:
- `docs/add-problem-header`
- `fix/filename-typo`
- `feat/add-solution`

### Step 4: Make Your Changes

#### Option A: Easy - Fix a Filename Typo

Pick a file with a typo from the list in [GOOD_FIRST_ISSUES.md](GOOD_FIRST_ISSUES.md):

```bash
# Example: Rename a file
git mv "MIssing number.py" "missing_number.py"
```

#### Option B: Easy - Add a Problem Header

1. Open any solution file that's missing a header
2. Add this to the top of the file:

```python
"""
LeetCode #XXX: Problem Name
Difficulty: Easy/Medium/Hard
Link: https://leetcode.com/problems/problem-name/

Time Complexity: O(?)
Space Complexity: O(?)
"""
```

3. Save the file

#### Option C: Medium - Add a New Solution

1. Copy a template:

```bash
cp .github/templates/solution_template.py my_solution.py
```

2. Edit `my_solution.py` with your solution
3. Test it works on LeetCode
4. Save the file

### Step 5: Check Your Changes

```bash
# See what files you changed
git status

# See the exact changes you made
git diff
```

### Step 6: Commit Your Changes

```bash
# Add your changes
git add .

# Commit with a descriptive message
git commit -m "Add: Header to missing_number.py"
```

Good commit message examples:
- `Fix: Rename 'MIssing number.py' to 'missing_number.py'`
- `Add: Problem header to 3sum solution`
- `Add: Solution for LeetCode #206 - Reverse Linked List`
- `Docs: Add time complexity to two sum solution`

### Step 7: Push to GitHub

```bash
# Push your changes to your fork
git push origin my-first-contribution
```

### Step 8: Create a Pull Request

1. Go to your fork on GitHub: `https://github.com/YOUR-USERNAME/leetcode-solutions`
2. You'll see a banner saying "Compare & pull request" - click it
3. Fill in the PR description:
   - **Title**: Brief description of your change
   - **Description**: Explain what you changed and why
4. Click **"Create pull request"**

Congratulations! 🎉 You've just made your first open source contribution!

## 📝 Pull Request Template

Use this template for your PR description:

```markdown
## What did you change?
[Describe your changes]

## Why did you make this change?
[Explain the reason]

## Which issue does this close?
Closes #[issue number] (if applicable)

## Checklist
- [ ] Tested the changes
- [ ] Followed the style guidelines
- [ ] Updated documentation (if needed)
```

## ❓ Common Issues and Solutions

### Issue: "Permission denied" when pushing

**Solution**: Make sure you're pushing to your fork, not the original repository:

```bash
# Check your remote URL
git remote -v

# Should show YOUR-USERNAME, not sahil261005
# If wrong, update it:
git remote set-url origin https://github.com/YOUR-USERNAME/leetcode-solutions.git
```

### Issue: "Merge conflict"

**Solution**: Pull the latest changes from the original repository:

```bash
# Add the original repo as upstream
git remote add upstream https://github.com/sahil261005/leetcode-solutions.git

# Fetch latest changes
git fetch upstream

# Merge them into your branch
git merge upstream/main
```

### Issue: Made changes to wrong branch

**Solution**: Create the correct branch and cherry-pick your commit:

```bash
# Create correct branch from main
git checkout main
git checkout -b correct-branch-name

# Cherry-pick your commit (use commit hash from git log)
git cherry-pick abc1234
```

## 🎯 What to Work On

Check these files for ideas:
1. **[GOOD_FIRST_ISSUES.md](GOOD_FIRST_ISSUES.md)** - 13 beginner-friendly tasks
2. **[CONTRIBUTING.md](CONTRIBUTING.md)** - Detailed contribution guidelines
3. **[examples/](examples/)** - See well-documented solutions

## 💡 Tips for Success

1. **Start small** - Fix a typo, add a comment, or improve documentation
2. **Read existing code** - See how others have formatted their solutions
3. **Use templates** - Templates in `.github/templates/` make it easy
4. **Ask for help** - Comment on issues or PRs if you're stuck
5. **Be patient** - Your PR will be reviewed, feedback is normal!

## 🎓 Learning Resources

- [GitHub Hello World Guide](https://guides.github.com/activities/hello-world/)
- [Git Tutorial](https://git-scm.com/docs/gittutorial)
- [Markdown Guide](https://www.markdownguide.org/)
- [LeetCode](https://leetcode.com/)

## 🏆 After Your First PR

Once your first PR is merged:
1. ⭐ Star the repository
2. 🎉 Celebrate your contribution!
3. 🔄 Make another contribution
4. 📢 Share your experience

## 💬 Need Help?

- **Stuck?** Open an issue with your question
- **Not sure?** Comment on the issue you want to work on
- **Found a bug?** Open a new issue describing it

## ✅ Quick Checklist

Before creating your PR, make sure:
- [ ] Code follows the existing style
- [ ] Files have proper extensions (`.py`, `.js`, `.sql`)
- [ ] Added descriptive commit messages
- [ ] Tested changes (if code)
- [ ] Read CONTRIBUTING.md

---

**You've got this! Your contribution, no matter how small, is valuable! 💪**

---

## 🎊 Congratulations!

After your first PR is merged, you'll be an open source contributor! Consider:
- Contributing to more issues
- Helping others with their PRs
- Sharing your experience to help others get started

**Happy Contributing! 🚀**
