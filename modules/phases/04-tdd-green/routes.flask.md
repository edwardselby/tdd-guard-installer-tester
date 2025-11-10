# TDD Green Phase: Flask Route Implementation

## Phase Focus: Minimal Implementation to Pass Tests

You are in the **GREEN** phase - write MINIMAL code to make failing tests pass.

🎯 **Critical Rule:** NO FAKE IMPLEMENTATIONS - Must be real, working code

## Flask Route Basics

### Blueprint Pattern (Recommended)
```python
from flask import Blueprint, request, jsonify

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/endpoint', methods=['POST'])
def endpoint():
    data = request.get_json()
    result = process_data(data)  # Delegate to business logic
    return jsonify(result), 200
```

### Application Pattern
```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/endpoint', methods=['POST'])
def endpoint():
    data = request.get_json()
    result = process_data(data)
    return jsonify(result), 200
```

## FAKE IMPLEMENTATION DETECTION - READ CAREFULLY

### ❌ BLOCKED: Hardcoded Return Values

**These will be REJECTED:**
```python
# FAKE: Hardcoded string
@bp.route('/users', methods=['GET'])
def get_users():
    return jsonify({"users": "hardcoded_list"})  # ❌ BLOCKED

# FAKE: Hardcoded number
@bp.route('/count', methods=['GET'])
def get_count():
    return jsonify({"count": 42})  # ❌ BLOCKED

# FAKE: Hardcoded list matching test expectation
@bp.route('/items', methods=['GET'])
def get_items():
    return jsonify([{"id": 1}, {"id": 2}])  # ❌ BLOCKED

# FAKE: Hardcoded dict matching test
@bp.route('/user/1', methods=['GET'])
def get_user():
    return jsonify({"id": 1, "name": "John"})  # ❌ BLOCKED
```

### ❌ BLOCKED: Test-Specific Logic

**These conditional patterns will be REJECTED:**
```python
# FAKE: Test-specific value check
@bp.route('/discount', methods=['POST'])
def calculate_discount():
    data = request.get_json()
    if data['price'] == 100.0:  # ❌ BLOCKED - test-specific
        return jsonify({"discount": 20.0})
    return jsonify({"discount": 0})

# FAKE: Test-specific length check
@bp.route('/validate', methods=['POST'])
def validate():
    data = request.get_json()
    if len(data['items']) == 3:  # ❌ BLOCKED - test-specific
        return jsonify({"valid": True})

# FAKE: Test-specific name check
@bp.route('/auth', methods=['POST'])
def authenticate():
    data = request.get_json()
    if data['username'] == 'testuser':  # ❌ BLOCKED
        return jsonify({"token": "fake_token"})
```

### ✅ ALLOWED: Real Implementations

**These patterns are ACCEPTABLE:**
```python
# REAL: Database query
@bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users]), 200

# REAL: Lookup table / configuration
@bp.route('/discount', methods=['POST'])
def calculate_discount():
    data = request.get_json()
    discount_rates = {
        'GOLD': 0.20,
        'SILVER': 0.10,
        'BRONZE': 0.05
    }
    rate = discount_rates.get(data['tier'], 0)
    discount = data['price'] * rate
    return jsonify({"discount": discount}), 200

# REAL: Business logic function
@bp.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    result = business_logic.calculate_tax(data)  # Real function
    return jsonify(result), 200

# REAL: Service layer delegation
@bp.route('/create', methods=['POST'])
def create_resource():
    data = request.get_json()
    resource = resource_service.create(data)  # Real service
    return jsonify(resource.to_dict()), 201
```

## Minimal Implementation Approach

### Start with Simplest Real Solution
```python
# Test expects: POST /api/users with {"name": "John"} → 201 Created

# Minimal GREEN implementation:
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    # Minimal validation
    if not data.get('name'):
        return jsonify({"error": "Name required"}), 400

    # Minimal creation (real, not fake)
    user = User(name=data['name'])
    db.session.add(user)
    db.session.commit()

    return jsonify(user.to_dict()), 201
```

**NOT this:**
```python
# ❌ FAKE - Hardcoded response
@bp.route('/users', methods=['POST'])
def create_user():
    return jsonify({"id": 1, "name": "John"}), 201  # BLOCKED!
```

## Flask Request Handling

### Getting JSON Data
```python
@bp.route('/endpoint', methods=['POST'])
def handle_post():
    data = request.get_json()

    # Access fields
    name = data.get('name')
    email = data.get('email')

    # Process...
    return jsonify(result), 200
```

### Query Parameters
```python
@bp.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)

    results = perform_search(query, page)
    return jsonify(results), 200
```

### URL Parameters
```python
@bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict()), 200
```

## Response Patterns

### Success Response (200 OK)
```python
@bp.route('/resource', methods=['GET'])
def get_resource():
    resource = fetch_resource()  # Real function
    return jsonify(resource), 200
```

### Created Response (201 Created)
```python
@bp.route('/resource', methods=['POST'])
def create_resource():
    data = request.get_json()
    resource = create_new_resource(data)  # Real function
    return jsonify(resource), 201
```

### No Content Response (204 No Content)
```python
@bp.route('/resource/<int:id>', methods=['DELETE'])
def delete_resource(id):
    delete_resource_by_id(id)  # Real function
    return '', 204
```

### Error Response (400 Bad Request)
```python
@bp.route('/resource', methods=['POST'])
def create_resource():
    data = request.get_json()

    if not validate_data(data):  # Real validation
        return jsonify({"error": "Invalid data"}), 400

    # Process valid data...
    return jsonify(result), 201
```

### Not Found Response (404 Not Found)
```python
@bp.route('/resource/<int:id>', methods=['GET'])
def get_resource(id):
    resource = find_resource(id)  # Real function

    if not resource:
        return jsonify({"error": "Resource not found"}), 404

    return jsonify(resource), 200
```

## Validation Patterns

### Input Validation (Real, Not Fake)
```python
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    # Real validation logic
    errors = []
    if not data.get('email'):
        errors.append("Email required")
    elif '@' not in data.get('email', ''):
        errors.append("Invalid email format")

    if errors:
        return jsonify({"errors": errors}), 400

    # Create user...
    return jsonify(result), 201
```

**NOT this:**
```python
# ❌ FAKE - Test-specific validation
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    # FAKE: Only validates specific test value
    if data.get('email') == 'invalid-email':  # ❌ BLOCKED
        return jsonify({"error": "Invalid email"}), 400

    return jsonify(result), 201
```

## Database Integration

### Using Flask-SQLAlchemy
```python
from models import User

@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    user = User(
        name=data['name'],
        email=data['email']
    )

    db.session.add(user)
    db.session.commit()

    return jsonify(user.to_dict()), 201
```

### Query Patterns
```python
# Get all
users = User.query.all()

# Get by ID
user = User.query.get(user_id)
user = User.query.get_or_404(user_id)  # Returns 404 if not found

# Filter
active_users = User.query.filter_by(active=True).all()
admin = User.query.filter(User.role == 'admin').first()

# Pagination
page = request.args.get('page', 1, type=int)
users = User.query.paginate(page=page, per_page=20)
```

## Delegating to Business Logic

### Thin Routes, Thick Services
```python
# routes.py
@bp.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()

    try:
        order = order_service.create_order(data)  # Delegate to service
        return jsonify(order.to_dict()), 201
    except ValidationError as e:
        return jsonify({"error": str(e)}), 400

# services/order_service.py
def create_order(data):
    # Business logic here
    # Validation, calculations, database operations
    # This is where complexity lives
    pass
```

## Error Handling

### Try-Except for Database Errors
```python
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    try:
        user = User(name=data['name'], email=data['email'])
        db.session.add(user)
        db.session.commit()
        return jsonify(user.to_dict()), 201

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "User already exists"}), 400
```

### Custom Exception Handling
```python
from exceptions import ValidationError, NotFoundError

@bp.route('/resource', methods=['POST'])
def create_resource():
    data = request.get_json()

    try:
        resource = service.create(data)
        return jsonify(resource), 201

    except ValidationError as e:
        return jsonify({"error": str(e)}), 400

    except NotFoundError as e:
        return jsonify({"error": str(e)}), 404
```

## Green Phase Checklist

Before marking implementation complete:

✅ Test passes with REAL implementation
✅ No hardcoded return values
✅ No test-specific conditional logic
✅ Works for any valid input (not just test data)
✅ Uses real database queries or business logic
✅ Proper error handling
✅ Follows Flask best practices

❌ Avoid:
- Hardcoded strings, numbers, lists, dicts
- `if input == "test_value"` patterns
- Mock/placeholder returns in production code
- Test-aware logic

## Transitioning to Refactor

Once test is GREEN with real implementation:
- Move to REFACTOR phase to improve code quality
- Extract duplicated logic
- Improve naming
- Add helper functions
- Optimize database queries

**Don't refactor until GREEN!** Get tests passing first, then improve.
