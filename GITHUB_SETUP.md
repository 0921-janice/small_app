# GitHub Repository Setup Guide

This guide will help you set up this project on GitHub with issues and pull requests.

## Initial Setup

1. **Create a new GitHub repository:**
   ```bash
   # On GitHub.com, create a new repository called "simple-project" or similar
   ```

2. **Initialize and push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Simple task manager application"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

## Creating Branches for Pull Requests

After the initial push, create feature branches:

```bash
# Branch 1: Add input validation
git checkout -b feature/add-input-validation
# Make changes to app.py (add validation)
git add .
git commit -m "Add input validation for task creation"
git push -u origin feature/add-input-validation

# Branch 2: Add error handling
git checkout main
git checkout -b feature/add-error-handling
# Make changes to app.py (add error handling)
git add .
git commit -m "Add comprehensive error handling"
git push -u origin feature/add-error-handling

# Branch 3: Add database support
git checkout main
git checkout -b feature/add-database-support
# Make changes to app.py (add database)
git add .
git commit -m "Add SQLite database support"
git push -u origin feature/add-database-support
```

## Creating Issues on GitHub

Use the GitHub web interface or GitHub CLI to create these issues:

### Issue 1: Add Input Validation
- **Title:** Add input validation for task creation
- **Description:** 
  ```
  Currently, the API accepts any input without validation. We should validate:
  - Title is required and not empty
  - Description is optional but should be a string
  - Status must be one of: open, in_progress, completed
  ```
- **Labels:** enhancement, bug

### Issue 2: Implement Error Handling
- **Title:** Add comprehensive error handling
- **Description:**
  ```
  The application currently doesn't handle errors gracefully. We need to:
  - Add try-catch blocks for database operations
  - Return proper HTTP status codes
  - Provide meaningful error messages
  ```
- **Labels:** enhancement

### Issue 3: Replace In-Memory Storage with Database
- **Title:** Replace in-memory storage with persistent database
- **Description:**
  ```
  Currently, tasks are stored in memory and lost on restart. We should:
  - Set up SQLite database
  - Create tasks table
  - Update all CRUD operations to use database
  ```
- **Labels:** enhancement, feature

### Issue 4: Add User Authentication
- **Title:** Implement user authentication
- **Description:**
  ```
  The application should support multiple users:
  - Add user registration/login
  - Associate tasks with users
  - Protect API endpoints with authentication
  ```
- **Labels:** enhancement, feature, security

## Using GitHub CLI (gh)

If you have GitHub CLI installed, you can create issues programmatically:

```bash
# Install gh if needed: brew install gh
gh auth login

# Create issues
gh issue create --title "Add input validation for task creation" \
  --body "Currently, the API accepts any input without validation. We should validate title, description, and status fields." \
  --label "enhancement,bug"

gh issue create --title "Add comprehensive error handling" \
  --body "The application currently doesn't handle errors gracefully. We need to add try-catch blocks and proper HTTP status codes." \
  --label "enhancement"

gh issue create --title "Replace in-memory storage with persistent database" \
  --body "Currently, tasks are stored in memory and lost on restart. We should set up SQLite database and update CRUD operations." \
  --label "enhancement,feature"

gh issue create --title "Add user authentication" \
  --body "The application should support multiple users with registration/login and protect API endpoints." \
  --label "enhancement,feature,security"
```

## Creating Pull Requests

After pushing branches, create pull requests:

```bash
# Using GitHub CLI
gh pr create --title "Add input validation" \
  --body "Implements validation for task creation API endpoint" \
  --base main \
  --head feature/add-input-validation

gh pr create --title "Add error handling" \
  --body "Adds comprehensive error handling across all endpoints" \
  --base main \
  --head feature/add-error-handling

gh pr create --title "Add database support" \
  --body "Replaces in-memory storage with SQLite database" \
  --base main \
  --head feature/add-database-support
```

Or use the GitHub web interface to create pull requests from the branches.

