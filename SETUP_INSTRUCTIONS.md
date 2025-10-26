# Setup Instructions for GitHub Repository

This project is a simple task management application with Flask, designed to test ticketing system integrations.

## Current Status

✅ Application created with Flask
✅ Three feature branches ready for pull requests:
   - `feature/add-input-validation`
   - `feature/add-error-handling`
   - `feature/add-database-support`
✅ Issues documented for GitHub

## Steps to Push to GitHub

### 1. Create GitHub Repository

Create a new repository on GitHub (e.g., `simple-project` or `task-manager-test`).

### 2. Add Remote and Push Main Branch

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### 3. Push Feature Branches

```bash
git push -u origin feature/add-input-validation
git push -u origin feature/add-error-handling
git push -u origin feature/add-database-support
```

### 4. Create Issues on GitHub

You can create issues manually through the GitHub web interface, or use the provided script:

```bash
# Make sure GitHub CLI is installed and authenticated
gh auth login

# Run the script
./create_github_issues.sh
```

Or create issues manually:
1. **Add input validation** - Validate task title, description, and status
2. **Add error handling** - Implement comprehensive error handling
3. **Replace in-memory storage** - Add database support
4. **Add user authentication** - Implement user login/registration

### 5. Create Pull Requests

After pushing branches, create pull requests:

**Option A: Using GitHub CLI**
```bash
gh pr create --title "Add input validation" \
  --body "Implements validation for task creation and update API endpoints" \
  --base main --head feature/add-input-validation

gh pr create --title "Add error handling" \
  --body "Adds comprehensive error handling across all endpoints" \
  --base main --head feature/add-error-handling

gh pr create --title "Add database support" \
  --body "Replaces in-memory storage with SQLite database" \
  --base main --head feature/add-database-support
```

**Option B: Using GitHub Web Interface**
1. Go to your repository on GitHub
2. Click "Pull requests" → "New pull request"
3. Select `feature/add-input-validation` → `main`
4. Add title and description
5. Click "Create pull request"
6. Repeat for other branches

## Testing the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Open browser to http://localhost:5000
```

## Branch Summary

- **main**: Initial application with in-memory storage
- **feature/add-input-validation**: Adds validation for task inputs
- **feature/add-error-handling**: Adds error handling across endpoints
- **feature/add-database-support**: Replaces in-memory storage with SQLite

## Next Steps

Once the repository is set up on GitHub, you can:
1. Link it to your ticketing system
2. Test issue creation and tracking
3. Test pull request workflows
4. Test notifications and integrations

