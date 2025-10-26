#!/bin/bash

# Script to create GitHub issues and pull requests using GitHub CLI
# Make sure you have GitHub CLI installed and authenticated: gh auth login

REPO_NAME=${1:-"simple-project"}

echo "Creating GitHub issues for $REPO_NAME..."

# Issue 1: Add Input Validation
gh issue create \
  --title "Add input validation for task creation" \
  --body "Currently, the API accepts any input without validation. We should validate:
- Title is required and not empty
- Description is optional but should be a string
- Status must be one of: open, in_progress, completed" \
  --label "enhancement,bug"

# Issue 2: Implement Error Handling
gh issue create \
  --title "Add comprehensive error handling" \
  --body "The application currently doesn't handle errors gracefully. We need to:
- Add try-catch blocks for database operations
- Return proper HTTP status codes
- Provide meaningful error messages" \
  --label "enhancement"

# Issue 3: Replace In-Memory Storage with Database
gh issue create \
  --title "Replace in-memory storage with persistent database" \
  --body "Currently, tasks are stored in memory and lost on restart. We should:
- Set up SQLite database
- Create tasks table
- Update all CRUD operations to use database" \
  --label "enhancement,feature"

# Issue 4: Add User Authentication
gh issue create \
  --title "Implement user authentication" \
  --body "The application should support multiple users:
- Add user registration/login
- Associate tasks with users
- Protect API endpoints with authentication" \
  --label "enhancement,feature,security"

echo "Issues created successfully!"
echo ""
echo "Now creating pull requests..."

# Get the remote URL or use default
REMOTE_URL=$(git remote get-url origin 2>/dev/null || echo "")

if [ -z "$REMOTE_URL" ]; then
  echo "Please add a remote repository first:"
  echo "  git remote add origin https://github.com/YOUR_USERNAME/$REPO_NAME.git"
  echo "  git push -u origin main"
  echo "  git push -u origin feature/add-input-validation"
  echo "  git push -u origin feature/add-error-handling"
  echo "  git push -u origin feature/add-database-support"
  exit 1
fi

# Create pull requests (make sure branches are pushed first)
echo "Creating pull requests (make sure all branches are pushed to GitHub)..."

gh pr create \
  --title "Add input validation" \
  --body "Implements validation for task creation and update API endpoints. Validates title, description, and status fields." \
  --base main \
  --head feature/add-input-validation || echo "PR creation failed - branch may not be pushed yet"

gh pr create \
  --title "Add error handling" \
  --body "Adds comprehensive error handling across all endpoints with proper HTTP status codes and error messages." \
  --base main \
  --head feature/add-error-handling || echo "PR creation failed - branch may not be pushed yet"

gh pr create \
  --title "Add database support" \
  --body "Replaces in-memory storage with SQLite database for persistent task storage." \
  --base main \
  --head feature/add-database-support || echo "PR creation failed - branch may not be pushed yet"

echo "Done!"

