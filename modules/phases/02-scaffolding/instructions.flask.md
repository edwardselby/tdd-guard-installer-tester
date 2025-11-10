# Scaffolding Phase: Creating Flask Project Structure

## Phase Focus: Setting Up File Structure

You are in the **SCAFFOLDING** phase - create directories, files, and basic imports.

🎯 **Set up structure** - no business logic yet, just boilerplate

## Creating Directory Structure

### Basic Commands
```bash
mkdir -p app/routes app/models app/services app/utils
mkdir -p tests
touch app/__init__.py app/routes/__init__.py app/models/__init__.py
touch app/services/__init__.py tests/conftest.py
```

## App Factory Setup

### Minimal app/__init__.py
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(config=None):
    app = Flask(__name__)

    if config:
        app.config.update(config)

    db.init_app(app)

    return app
```

## Configuration File

### config.py
```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dev.db'
```

## Test Configuration (conftest.py)

### Basic Test Fixtures
```python
import pytest
from app import create_app, db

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

@pytest.fixture
def runner(app):
    """CLI runner"""
    return app.test_cli_runner()
```

## Blueprint Scaffolding

### Empty Blueprint File
```python
# app/routes/auth.py
from flask import Blueprint, request, jsonify

bp = Blueprint('auth', __name__, url_prefix='/auth')

# Routes will be added here
```

### Register Blueprints
```python
# app/__init__.py (updated)
def create_app(config=None):
    app = Flask(__name__)

    # ... config ...

    db.init_app(app)

    # Register blueprints
    from app.routes import auth
    app.register_blueprint(auth.bp)

    return app
```

## Model Scaffolding

### Empty Model File
```python
# app/models/user.py
from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'created_at': self.id.isoformat() if self.created_at else None
        }
```

## Requirements File

### requirements.txt
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
pytest==7.4.0
pytest-flask==1.2.0
```

## Scaffolding Checklist

✅ Directory structure created
✅ __init__.py files in place
✅ App factory created
✅ Configuration file set up
✅ Test fixtures configured
✅ Empty blueprint files created
✅ Dependencies listed

## What NOT to Do in Scaffolding

❌ Don't write business logic
❌ Don't implement routes yet
❌ Don't write tests yet
❌ Don't add complex validations

✓ Just create structure and imports

## Next Phase: TDD Red

After scaffolding complete:
1. Write first failing test
2. See it fail
3. Then implement (TDD Green phase)
