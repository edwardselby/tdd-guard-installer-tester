# Planning Phase: Flask Application Architecture

## Phase Focus: Design Before Implementation

You are in the **PLANNING** phase - design architecture and plan implementation approach.

🎯 **No coding yet** - focus on design, interfaces, and approach

## Flask Application Structure

### Recommended Project Layout
```
your-flask-app/
├── app/
│   ├── __init__.py          # App factory
│   ├── models/              # Database models
│   │   ├── __init__.py
│   │   └── user.py
│   ├── routes/              # Route blueprints
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── api.py
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── user_service.py
│   └── utils/               # Helper functions
│       └── validators.py
├── tests/
│   ├── conftest.py          # Test fixtures
│   ├── test_auth.py
│   └── test_api.py
├── config.py                # Configuration
├── requirements.txt
└── run.py                   # Application entry point
```

## App Factory Pattern

### Why Use App Factory
✓ Better testing - create app instances with different configs
✓ Multiple environments (dev, test, prod)
✓ Cleaner dependency management
✓ Blueprint registration in one place

### Basic App Factory
```python
# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(config=None):
    app = Flask(__name__)

    # Load configuration
    if config:
        app.config.update(config)
    else:
        app.config.from_object('config.DevelopmentConfig')

    # Initialize extensions
    db.init_app(app)

    # Register blueprints
    from app.routes import auth, api
    app.register_blueprint(auth.bp)
    app.register_blueprint(api.bp)

    return app
```

## Blueprint Organization

### Feature-Based Blueprints
```python
# app/routes/auth.py
from flask import Blueprint

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/login', methods=['POST'])
def login():
    pass

@bp.route('/logout', methods=['POST'])
def logout():
    pass
```

### API Versioning
```python
# app/routes/api_v1.py
bp = Blueprint('api_v1', __name__, url_prefix='/api/v1')

# app/routes/api_v2.py
bp = Blueprint('api_v2', __name__, url_prefix='/api/v2')
```

## Database Design

### Model Planning
Consider:
- What entities do you need?
- What relationships exist?
- What fields are required?
- What validations are needed?
- What indexes for performance?

### Example Model Structure
```python
# app/models/user.py
from app import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    posts = db.relationship('Post', backref='author', lazy='dynamic')
```

## API Design

### RESTful Endpoint Planning

**Resources and HTTP Methods:**
```
GET    /api/users          - List users
POST   /api/users          - Create user
GET    /api/users/{id}     - Get user by ID
PUT    /api/users/{id}     - Update user
DELETE /api/users/{id}     - Delete user
```

### Response Format Planning
```json
{
  "status": "success|error",
  "data": { },
  "message": "Optional message",
  "errors": [ ]
}
```

## Service Layer Design

### Separating Concerns
- **Routes:** Handle HTTP (request/response)
- **Services:** Business logic
- **Models:** Data persistence

### Service Structure
```python
# app/services/user_service.py
def create_user(data):
    # Validation
    # Business logic
    # Database operations
    # Return result
    pass

def authenticate_user(email, password):
    # Authentication logic
    pass
```

## Configuration Planning

### Environment-Based Config
```python
# config.py
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dev.db'

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test.db'

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
```

## Testing Strategy Planning

### What to Test
- Routes: HTTP status codes, response structure
- Services: Business logic correctness
- Models: Database operations, validations
- Integration: Full request/response flow

### Test Organization
```
tests/
├── conftest.py              # Shared fixtures
├── test_auth_routes.py      # Auth endpoint tests
├── test_user_service.py     # User service tests
└── test_user_model.py       # User model tests
```

## Error Handling Strategy

### Global Error Handlers
```python
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": "Bad request"}), 400
```

### Custom Exceptions
```python
# app/exceptions.py
class ValidationError(Exception):
    pass

class NotFoundError(Exception):
    pass
```

## Authentication & Authorization Planning

### Authentication Options
- JWT tokens
- Session-based
- OAuth2
- API keys

### Authorization Strategy
- Role-based access control (RBAC)
- Permission decorators
- Route protection

## Planning Phase Checklist

Before moving to implementation:

✅ **Architecture Decided:**
- Project structure defined
- Blueprint organization clear
- Service layer design planned

✅ **Data Model Designed:**
- Entities identified
- Relationships mapped
- Required fields listed

✅ **API Endpoints Planned:**
- RESTful routes defined
- Request/response formats specified
- Status codes determined

✅ **Testing Approach Defined:**
- Test organization decided
- Key test scenarios identified

## Transitioning to Implementation

Once planning is complete:
1. **Next Phase:** Scaffolding - create file structure
2. **Then:** TDD Red - write first test
3. **Then:** TDD Green - implement to pass test

**Don't start coding during planning!**
Focus on design, architecture, and approach.
