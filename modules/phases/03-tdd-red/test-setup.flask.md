# TDD Red Phase: Flask Test Setup

## Phase Focus: Setting Up Test Files and Fixtures

You are in the **RED** phase - setting up test infrastructure before writing assertions.

## Creating Test Files

### Test File Naming
```
tests/
├── test_auth.py          # Auth-related tests
├── test_users.py         # User CRUD tests
└── test_api.py           # API endpoint tests
```

Convention: `test_*.py` or `*_test.py`

## Basic Test Structure

### Minimal Test File
```python
import pytest
from app import create_app, db

def test_placeholder():
    """Placeholder test to verify setup"""
    assert True
```

## Flask Test Client Setup

### Using Client Fixture
```python
def test_app_exists(client):
    """Test that app and client are configured"""
    assert client is not None
```

### Making Test Requests
```python
def test_endpoint_structure(client):
    """Test basic endpoint accessibility"""
    response = client.get('/api/health')
    # Will fail because endpoint doesn't exist yet - that's expected!
```

## Database Test Setup

### Using App Context
```python
def test_database_connection(app):
    """Test database is accessible"""
    with app.app_context():
        # Database operations here
        pass
```

### Creating Test Data in Setup
```python
@pytest.fixture
def sample_user(app):
    """Create a sample user for testing"""
    with app.app_context():
        from app.models import User
        user = User(email='test@example.com')
        db.session.add(user)
        db.session.commit()
        yield user
        # Cleanup happens automatically with db fixture
```

## Test Imports

### Common Imports
```python
import pytest
import json
from app import create_app, db
from app.models import User  # Import models as needed
```

## Test Class Organization (Optional)

### Grouping Related Tests
```python
class TestAuthentication:
    """Group authentication tests"""

    def test_login_endpoint_exists(self, client):
        response = client.post('/auth/login')
        # Assertion here

    def test_logout_endpoint_exists(self, client):
        response = client.post('/auth/logout')
        # Assertion here
```

## Test Setup Best Practices

### One Test File Per Feature
✓ **Good:**
```
tests/test_auth.py        # All auth tests
tests/test_users.py       # All user tests
```

✗ **Avoid:**
```
tests/test_everything.py  # Too broad
```

### Clear Test Names
✓ **Good:**
```python
def test_login_with_valid_credentials_returns_token(client):
    pass

def test_login_with_invalid_credentials_returns_401(client):
    pass
```

✗ **Avoid:**
```python
def test_login(client):  # Too vague
    pass
```

## Setup Phase Checklist

✅ Test file created with proper naming
✅ Basic imports added
✅ Test client fixture available
✅ App context accessible
✅ Ready to write test assertions

## What NOT to Do

❌ Don't write test assertions yet (next phase)
❌ Don't implement routes
❌ Don't add business logic

✓ Just set up test file structure

## Next: Write Assertions

After setup complete:
- Move to test-assertions phase
- Write actual test expectations
- See tests fail (RED)
- Then implement (GREEN)
