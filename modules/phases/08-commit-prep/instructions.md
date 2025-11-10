# Commit Preparation Phase: Finalizing Changes

## Phase Focus: Preparing for Version Control

You are in the **COMMIT PREPARATION** phase - reviewing and committing your work.

🎯 **Commit thoughtfully** - clear messages, organized changes, complete work

## Pre-Commit Review

### Final Checklist

✅ All tests passing
✅ Code reviewed and refactored
✅ Documentation updated
✅ CHANGELOG.md updated
✅ No debug code or comments
✅ No commented-out code
✅ No console.log or print statements (unless intentional)
✅ Requirements/dependencies updated

### Running Final Tests

```bash
# Run all tests
pytest

# With coverage
pytest --cov=app tests/

# Specific test file
pytest tests/test_auth.py -v
```

### Code Quality Checks

```bash
# Lint with flake8
flake8 app/ tests/

# Format check with black
black --check app/ tests/

# Type checking (if using mypy)
mypy app/
```

## Git Workflow

### Check Status

```bash
git status
```

Review:
- Modified files
- Untracked files
- Staged files

### Stage Changes

**Stage specific files:**
```bash
git add app/routes/auth.py
git add tests/test_auth.py
git add CHANGELOG.md
```

**Stage by pattern:**
```bash
git add app/models/*.py
git add tests/test_*.py
```

**Stage all changes:**
```bash
git add .
```

### Review Staged Changes

```bash
# See what will be committed
git diff --staged

# Detailed view of specific file
git diff --staged app/routes/auth.py
```

## Writing Commit Messages

### Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

### Types

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, no logic change)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

### Good Commit Messages

**Feature:**
```
feat: Add user authentication with JWT tokens

Implement login and registration endpoints with JWT token generation.
Includes password hashing with bcrypt and token verification middleware.

- POST /auth/register - Create new user
- POST /auth/login - Authenticate and get token
- Add @require_auth decorator for protected routes

Tests: 12 new tests covering auth flows
```

**Bug Fix:**
```
fix: Prevent duplicate user registration

Add unique constraint validation before creating user in database.
Previously, race conditions could create duplicate emails.

Closes #42
```

**Refactor:**
```
refactor: Extract user service layer from routes

Move business logic from route handlers to dedicated service module.
Improves testability and separation of concerns.

- Created app/services/user_service.py
- Updated route handlers to use service
- All existing tests still pass
```

**Documentation:**
```
docs: Update API documentation for user endpoints

Add request/response examples for all user-related endpoints.
Include authentication header requirements and error responses.
```

### Commit Message Best Practices

✓ Use imperative mood ("Add feature" not "Added feature")
✓ Keep subject line under 50 characters
✓ Capitalize subject line
✓ No period at end of subject
✓ Separate subject and body with blank line
✓ Wrap body at 72 characters
✓ Explain what and why, not how
✓ Reference issues/PRs in footer

❌ Avoid vague messages ("Fix bug", "Update code")
❌ Don't commit commented-out code
❌ Don't mix unrelated changes

## Making the Commit

### Simple commit:
```bash
git commit -m "feat: Add user authentication endpoints"
```

### Detailed commit with editor:
```bash
git commit
# Opens editor for multi-line message
```

### Amend last commit (if needed):
```bash
# Add forgotten file
git add forgotten_file.py
git commit --amend --no-edit

# Fix commit message
git commit --amend -m "New commit message"
```

## Branching Strategy

### Feature Branch Workflow

```bash
# Create feature branch
git checkout -b feature/user-authentication

# Work on feature...
# Commit changes...

# Push to remote
git push -u origin feature/user-authentication
```

### Syncing with Main

```bash
# Update main branch
git checkout main
git pull origin main

# Rebase feature branch
git checkout feature/user-authentication
git rebase main

# Or merge main into feature
git merge main
```

## Pull Request Preparation

### Before Creating PR

✅ All tests passing
✅ Branch up to date with main
✅ Commits are clean and logical
✅ Documentation updated
✅ CHANGELOG.md includes changes

### PR Title

Follow same format as commit messages:
```
feat: Add user authentication with JWT
```

### PR Description Template

```markdown
## Summary
Brief description of what this PR does.

## Changes
- Added user authentication endpoints
- Implemented JWT token generation
- Created auth middleware
- Updated documentation

## Testing
- [ ] All existing tests pass
- [ ] New tests added and passing
- [ ] Manually tested login/registration flow

## Screenshots (if applicable)
[Add screenshots for UI changes]

## Related Issues
Closes #42
Related to #38
```

## Final Review

### Self-Review Checklist

Before committing, ask yourself:

✅ Does this code do what it's supposed to do?
✅ Are all tests passing?
✅ Is the code readable and maintainable?
✅ Are there any edge cases not handled?
✅ Is error handling appropriate?
✅ Is documentation up to date?
✅ Would this be easy for someone else to review?

## What NOT to Do

❌ Don't commit broken tests
❌ Don't commit debug code
❌ Don't use vague commit messages
❌ Don't mix multiple features in one commit
❌ Don't commit sensitive data (keys, passwords)
❌ Don't commit large binary files
❌ Don't skip documentation updates

✓ Commit working, tested code
✓ Write clear, descriptive messages
✓ Keep commits focused and atomic
✓ Update documentation
✓ Review changes before committing

## After Committing

### Push to Remote

```bash
git push origin feature/user-authentication
```

### Create Pull Request

Use GitHub/GitLab/Bitbucket interface to create PR from your feature branch to main.

### Code Review

Be ready to:
- Address reviewer feedback
- Make requested changes
- Answer questions about implementation
- Discuss design decisions

## You've Completed the TDD Cycle!

🎉 Congratulations! You've gone through:
1. Planning
2. Scaffolding
3. TDD Red (test setup, test data, test assertions)
4. TDD Green (routes, models, services)
5. Refactoring
6. Integration
7. Documentation
8. Commit preparation

Ready to start the next feature!
