# Integration Phase: Assembling Flask Application

## Phase Focus: Wiring Components Together

You are in the **INTEGRATION** phase - connecting blueprints, models, and services into a complete application.

🎯 **Connect all pieces** - ensure components work together correctly

## Application Assembly

### App Factory Integration

**Complete app/__init__.py:**
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app(config=None):
    app = Flask(__name__)

    # Load configuration
    if config:
        app.config.update(config)
    else:
        app.config.from_object('config.DevelopmentConfig')

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from app.routes.auth import bp as auth_bp
    from app.routes.users import bp as users_bp
    from app.routes.posts import bp as posts_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(posts_bp)

    # Register error handlers
    register_error_handlers(app)

    # Import models for migrations
    from app.models import user, post

    return app

def register_error_handlers(app):
    """Register global error handlers"""
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Resource not found'}, 404

    @app.errorhandler(400)
    def bad_request(error):
        return {'error': 'Bad request'}, 400

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return {'error': 'Internal server error'}, 500
```

## Blueprint Registration

### Organizing Multiple Blueprints

**Auth Blueprint:**
```python
# app/routes/auth.py
from flask import Blueprint

bp = Blueprint('auth', __name__, url_prefix='/auth')

# Routes registered here...
```

**API Blueprint with Versioning:**
```python
# app/routes/api_v1.py
from flask import Blueprint

bp = Blueprint('api_v1', __name__, url_prefix='/api/v1')

# API routes here...
```

**Admin Blueprint:**
```python
# app/routes/admin.py
from flask import Blueprint

bp = Blueprint('admin', __name__, url_prefix='/admin')

# Admin routes here...
```

## Configuration Management

### Environment-Based Configuration

**config.py:**
```python
import os

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DEV_DATABASE_URL',
        'sqlite:///dev.db'
    )
    SQLALCHEMY_ECHO = True  # Log SQL queries

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

    # Security settings
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 3600

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

### Using Configuration

**Loading from environment:**
```python
def create_app(config_name=None):
    app = Flask(__name__)

    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app.config.from_object(config[config_name])

    # ...
```

## Model Integration

### Importing Models for Migrations

**app/__init__.py:**
```python
def create_app(config=None):
    # ... app setup ...

    # Import all models so Flask-Migrate can detect them
    with app.app_context():
        from app.models import user, post, comment, tag

    return app
```

### Model Relationships Across Files

**app/models/user.py:**
```python
from app import db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)

    # Relationship
    posts = db.relationship('Post', backref='author', lazy='dynamic')
```

**app/models/post.py:**
```python
from app import db

class Post(db.Model):
    __tablename__ = 'posts'
    id = db.Column(db.Integer, primary_key=True)

    # Foreign key
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
```

## Middleware and Extensions

### Request/Response Hooks

**Adding CORS:**
```python
from flask_cors import CORS

def create_app(config=None):
    app = Flask(__name__)

    # Enable CORS for API routes
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # ...
```

**Logging Requests:**
```python
@app.before_request
def log_request():
    """Log each request"""
    app.logger.info(f'{request.method} {request.path}')

@app.after_request
def log_response(response):
    """Log response status"""
    app.logger.info(f'Response: {response.status_code}')
    return response
```

## Database Initialization

### Migration Setup

**Initialize migrations:**
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

**Custom CLI Commands:**
```python
# app/commands.py
import click
from app import db
from app.models import User

def register_commands(app):
    @app.cli.command()
    def init_db():
        """Initialize the database"""
        db.create_all()
        click.echo('Database initialized')

    @app.cli.command()
    def seed_db():
        """Seed database with sample data"""
        admin = User(email='admin@example.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        click.echo('Database seeded')

# In app/__init__.py
def create_app(config=None):
    # ... app setup ...

    from app.commands import register_commands
    register_commands(app)

    return app
```

## Testing Integration

### Full Application Tests

**tests/test_integration.py:**
```python
def test_full_user_workflow(client):
    """Test complete user creation and authentication flow"""

    # Register user
    response = client.post('/auth/register', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert response.status_code == 201

    # Login
    response = client.post('/auth/login', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert response.status_code == 200
    token = response.get_json()['token']

    # Access protected route
    headers = {'Authorization': f'Bearer {token}'}
    response = client.get('/users/me', headers=headers)
    assert response.status_code == 200
    assert response.get_json()['email'] == 'test@example.com'
```

## Health Check Endpoint

### Application Status

**app/routes/health.py:**
```python
from flask import Blueprint, jsonify
from app import db

bp = Blueprint('health', __name__)

@bp.route('/health')
def health_check():
    """Health check endpoint"""
    try:
        # Test database connection
        db.session.execute('SELECT 1')
        db_status = 'healthy'
    except:
        db_status = 'unhealthy'

    return jsonify({
        'status': 'ok' if db_status == 'healthy' else 'error',
        'database': db_status
    })
```

## Integration Checklist

✅ All blueprints registered
✅ Database models imported
✅ Extensions initialized
✅ Error handlers configured
✅ Configuration loaded
✅ Middleware applied
✅ CLI commands added
✅ Integration tests passing

## Common Integration Issues

### Blueprint Import Errors
```python
# ✗ Circular import
# app/__init__.py imports routes
# routes import db from app

# ✓ Use late imports
def create_app():
    app = Flask(__name__)
    db.init_app(app)

    # Import after app/db setup
    from app.routes import auth_bp
    app.register_blueprint(auth_bp)
```

### Database Context Issues
```python
# ✗ Missing context
def init_data():
    user = User(email='test@example.com')
    db.session.add(user)  # Error: no app context

# ✓ Use app context
def init_data():
    with app.app_context():
        user = User(email='test@example.com')
        db.session.add(user)
        db.session.commit()
```

## What NOT to Do

❌ Don't forget to register blueprints
❌ Don't skip error handlers
❌ Don't ignore circular imports
❌ Don't forget app context for DB operations
❌ Don't hardcode configuration

✓ Register all components
✓ Handle errors gracefully
✓ Use proper import order
✓ Test full workflows
✓ Use environment-based config

## Next Phase: Documentation

After integration:
- Document API endpoints
- Update changelog
- Write deployment instructions
