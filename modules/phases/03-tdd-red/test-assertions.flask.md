# TDD Red Phase: Writing Test Assertions (Flask)

## Phase Focus: Writing Failing Tests for Flask Endpoints

You are in the **RED** phase - write tests that FAIL because implementation doesn't exist yet.

## Flask Test Client Usage

### Basic Endpoint Testing Pattern
```python
def test_endpoint_name(client):
    response = client.post('/api/endpoint', json={
        'field1': 'value1',
        'field2': 'value2'
    })

    assert response.status_code == 200
    data = response.get_json()
    assert data['result'] == 'expected_value'
```

### HTTP Methods

**GET Requests:**
```python
response = client.get('/api/resource/123')
response = client.get('/api/list?page=1&limit=10')
```

**POST Requests:**
```python
response = client.post('/api/create', json=payload)
response = client.post('/api/upload', data=form_data)
```

**PUT/PATCH Requests:**
```python
response = client.put('/api/update/123', json=updates)
response = client.patch('/api/partial/123', json=partial_data)
```

**DELETE Requests:**
```python
response = client.delete('/api/resource/123')
```

## Status Code Assertions

### Success Codes (2xx)
```python
assert response.status_code == 200  # OK
assert response.status_code == 201  # Created
assert response.status_code == 204  # No Content
```

### Client Error Codes (4xx)
```python
assert response.status_code == 400  # Bad Request
assert response.status_code == 401  # Unauthorized
assert response.status_code == 403  # Forbidden
assert response.status_code == 404  # Not Found
assert response.status_code == 422  # Unprocessable Entity
```

### Server Error Codes (5xx)
```python
assert response.status_code == 500  # Internal Server Error
```

## JSON Response Assertions

### Basic Structure Validation
```python
data = response.get_json()
assert data is not None
assert isinstance(data, dict)
assert 'expected_key' in data
```

### Field Value Assertions
```python
data = response.get_json()
assert data['status'] == 'success'
assert data['count'] == 5
assert data['name'] == 'John Doe'
```

### Nested Data Assertions
```python
data = response.get_json()
assert 'user' in data
assert data['user']['email'] == 'test@example.com'
assert len(data['items']) == 3
```

### List Response Assertions
```python
data = response.get_json()
assert isinstance(data, list)
assert len(data) > 0
assert all('id' in item for item in data)
```

## Request Headers and Authentication

### Setting Headers
```python
response = client.post('/api/endpoint',
    json=payload,
    headers={'Authorization': 'Bearer token123'}
)
```

### Content-Type Headers
```python
response = client.post('/api/endpoint',
    data=json.dumps(payload),
    headers={'Content-Type': 'application/json'}
)
```

## Error Handling Tests

### Testing Validation Errors
```python
def test_create_with_invalid_data(client):
    response = client.post('/api/users', json={
        'email': 'invalid-email'  # Missing @ symbol
    })

    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data
    assert 'email' in data['error'].lower()
```

### Testing Missing Fields
```python
def test_create_with_missing_fields(client):
    response = client.post('/api/users', json={})

    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data
```

### Testing Not Found
```python
def test_get_nonexistent_resource(client):
    response = client.get('/api/users/99999')

    assert response.status_code == 404
```

## Flask-Specific Testing Patterns

### Testing with App Context
```python
def test_endpoint_with_context(client, app):
    with app.app_context():
        response = client.get('/api/endpoint')
        assert response.status_code == 200
```

### Testing with Database Session
```python
def test_create_persists_to_db(client, db_session):
    response = client.post('/api/users', json={'name': 'Test'})

    assert response.status_code == 201
    # Verify database state (if needed in test)
```

## Assertion Best Practices

### Clear, Specific Assertions
✓ **Good:**
```python
assert response.status_code == 201
assert data['user_id'] == 123
assert data['email'] == 'test@example.com'
```

✗ **Avoid Vague Assertions:**
```python
assert response  # Too vague
assert data  # Not specific enough
```

### One Concept Per Test
✓ **Good - Focused Test:**
```python
def test_create_returns_created_status():
    response = client.post('/api/users', json=valid_data)
    assert response.status_code == 201
```

✗ **Avoid Testing Multiple Behaviors:**
```python
def test_everything():  # Too broad
    # Tests create, update, delete, list all in one
```

### Test Data Independence
✓ **Good - Self-Contained:**
```python
def test_create_user(client):
    user_data = {'name': 'John', 'email': 'john@example.com'}
    response = client.post('/api/users', json=user_data)
    assert response.status_code == 201
```

✗ **Avoid Depending on Other Tests:**
```python
def test_update_user(client):
    # Assumes user created by previous test - BAD!
    response = client.put('/api/users/1', json={'name': 'Jane'})
```

## Common Test Patterns for Flask

### Testing List Endpoints
```python
def test_list_users_returns_array(client):
    response = client.get('/api/users')

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
```

### Testing Pagination
```python
def test_list_users_with_pagination(client):
    response = client.get('/api/users?page=1&per_page=10')

    assert response.status_code == 200
    data = response.get_json()
    assert 'items' in data
    assert 'total' in data
    assert 'page' in data
```

### Testing Filtering
```python
def test_list_users_with_filter(client):
    response = client.get('/api/users?status=active')

    assert response.status_code == 200
    data = response.get_json()
    assert all(user['status'] == 'active' for user in data)
```

## RED Phase Reminder

🔴 **You are writing FAILING tests**
- Implementation doesn't exist yet
- Tests should FAIL when run
- This proves tests are actually testing something
- Next phase (GREEN) will make them pass

❌ **Don't write implementation now:**
- Only write test code
- No route implementations
- No business logic
- Just clear, failing tests defining expected behavior
