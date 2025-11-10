# TDD Red Phase: Flask Test Data and Fixtures

## Phase Focus: Creating Test Fixtures and Mock Data

You are in the **RED** phase - setting up test data and fixtures for comprehensive testing.

🎯 **Create reusable test data** - fixtures, factories, and mock objects

## Pytest Fixtures for Flask

### App-Level Fixtures

Already available from conftest.py:
```python
@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app({'TESTING': True})
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    """Test client"""
    return app.test_client()
```

### Creating Data Fixtures

#### Simple Model Fixture
```python
@pytest.fixture
def sample_user(app):
    """Create a test user"""
    with app.app_context():
        from app.models import User
        user = User(
            email='test@example.com',
            username='testuser',
            password_hash='hashed_password'
        )
        db.session.add(user)
        db.session.commit()
        yield user
        # Cleanup handled by app fixture
```

#### Multiple Records Fixture
```python
@pytest.fixture
def users_list(app):
    """Create multiple test users"""
    with app.app_context():
        users = [
            User(email=f'user{i}@example.com', username=f'user{i}')
            for i in range(3)
        ]
        db.session.add_all(users)
        db.session.commit()
        yield users
```

#### Related Data Fixture
```python
@pytest.fixture
def user_with_posts(app):
    """Create user with associated posts"""
    with app.app_context():
        user = User(email='author@example.com')
        db.session.add(user)
        db.session.flush()  # Get user.id

        post1 = Post(title='Post 1', user_id=user.id)
        post2 = Post(title='Post 2', user_id=user.id)
        db.session.add_all([post1, post2])
        db.session.commit()

        yield {'user': user, 'posts': [post1, post2]}
```

## Using Fixtures in Tests

### Single Fixture
```python
def test_user_exists(client, sample_user):
    """Test user can be retrieved"""
    response = client.get(f'/users/{sample_user.id}')
    assert response.status_code == 200
```

### Multiple Fixtures
```python
def test_list_users(client, users_list):
    """Test listing all users"""
    response = client.get('/users')
    data = response.get_json()
    assert len(data['users']) == 3
```

### Nested Fixtures
```python
def test_user_posts(client, user_with_posts):
    """Test user's posts endpoint"""
    user = user_with_posts['user']
    response = client.get(f'/users/{user.id}/posts')
    data = response.get_json()
    assert len(data['posts']) == 2
```

## Fixture Scopes

### Function Scope (Default)
```python
@pytest.fixture  # New instance per test
def fresh_user(app):
    with app.app_context():
        user = User(email='fresh@example.com')
        db.session.add(user)
        db.session.commit()
        yield user
```

### Session Scope (Use Sparingly)
```python
@pytest.fixture(scope='session')
def static_config():
    """Configuration data that never changes"""
    return {'API_VERSION': 'v1', 'MAX_ITEMS': 100}
```

## Test Data Patterns

### Arrange-Act-Assert with Fixtures

#### Arrange (Fixture provides data)
```python
@pytest.fixture
def login_credentials():
    return {'email': 'test@example.com', 'password': 'password123'}

def test_login(client, sample_user, login_credentials):
    # Act
    response = client.post('/auth/login', json=login_credentials)

    # Assert
    assert response.status_code == 200
```

### Parametrized Data
```python
@pytest.mark.parametrize('email,expected_valid', [
    ('valid@example.com', True),
    ('invalid-email', False),
    ('', False),
])
def test_email_validation(client, email, expected_valid):
    response = client.post('/users', json={'email': email})
    if expected_valid:
        assert response.status_code == 201
    else:
        assert response.status_code == 400
```

## Mocking External Dependencies

### Mocking with pytest-mock
```python
def test_email_sending(client, mocker):
    """Test email service is called"""
    mock_send = mocker.patch('app.services.email.send_email')

    response = client.post('/users/register', json={
        'email': 'new@example.com',
        'password': 'password123'
    })

    assert response.status_code == 201
    mock_send.assert_called_once()
```

### Mocking Database Queries
```python
def test_user_not_found(client, mocker):
    """Test handling of missing user"""
    mocker.patch('app.models.User.query.get', return_value=None)

    response = client.get('/users/999')
    assert response.status_code == 404
```

## Authentication Fixtures

### Authenticated Client
```python
@pytest.fixture
def auth_headers(client, sample_user):
    """Create authentication headers"""
    response = client.post('/auth/login', json={
        'email': sample_user.email,
        'password': 'password123'
    })
    token = response.get_json()['token']
    return {'Authorization': f'Bearer {token}'}

def test_protected_endpoint(client, auth_headers):
    """Test endpoint requiring authentication"""
    response = client.get('/protected', headers=auth_headers)
    assert response.status_code == 200
```

## Test Data Best Practices

### ✓ Keep Fixtures Focused
```python
# Good: Single responsibility
@pytest.fixture
def admin_user(app):
    with app.app_context():
        user = User(email='admin@example.com', role='admin')
        db.session.add(user)
        db.session.commit()
        yield user
```

### ✓ Use Factories for Complex Objects
```python
def create_user(**kwargs):
    """User factory function"""
    defaults = {
        'email': 'default@example.com',
        'username': 'defaultuser',
        'is_active': True
    }
    defaults.update(kwargs)
    return User(**defaults)

@pytest.fixture
def custom_user(app):
    with app.app_context():
        user = create_user(email='custom@example.com', is_active=False)
        db.session.add(user)
        db.session.commit()
        yield user
```

### ✓ Clean Test Data
```python
@pytest.fixture
def clean_database(app):
    """Ensure clean state"""
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield
        db.session.remove()
```

## What NOT to Do

❌ Don't create fixtures without cleanup
❌ Don't share mutable data between tests
❌ Don't make fixtures too complex
❌ Don't forget app_context for database operations

✓ Use fixtures for reusable test data
✓ Keep fixtures simple and focused
✓ Clean up after tests
✓ Use appropriate scopes

## Data Setup Checklist

✅ Fixtures created for common test data
✅ Authentication helpers available
✅ Mocking strategy defined
✅ Factory functions for complex objects
✅ Parametrized tests for multiple scenarios
✅ Cleanup handled properly

## Next: Write Full Assertions

After test data setup:
- Use fixtures in comprehensive tests
- Write assertions that verify behavior
- See tests fail (RED phase complete)
- Move to GREEN phase for implementation
