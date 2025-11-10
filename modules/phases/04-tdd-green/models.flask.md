# TDD Green Phase: Flask SQLAlchemy Models

## Phase Focus: Implementing Database Models

You are in the **GREEN** phase - implementing SQLAlchemy models to make tests pass.

🎯 **Write real model code** - no fake implementations, actual database operations

## Model Implementation Rules

### ❌ BLOCKED: Fake Model Implementations

**Hardcoded Values:**
```python
# ❌ BLOCKED
class User(db.Model):
    def get_full_name(self):
        return "Hardcoded Name"  # Always returns same value
```

**Stub Methods:**
```python
# ❌ BLOCKED
class User(db.Model):
    def authenticate(self, password):
        pass  # Does nothing
        return True  # Always succeeds
```

**Test-Specific Logic:**
```python
# ❌ BLOCKED
class User(db.Model):
    def to_dict(self):
        if self.email == 'test@example.com':  # Test-specific check
            return {'special': 'case'}
```

### ✅ ALLOWED: Real Model Implementations

**Proper Field Operations:**
```python
# ✅ ALLOWED
class User(db.Model):
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
```

**Real Business Logic:**
```python
# ✅ ALLOWED
class User(db.Model):
    def authenticate(self, password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)
```

**Generic Serialization:**
```python
# ✅ ALLOWED
class User(db.Model):
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
```

## Basic Model Structure

### Minimal Model
```python
from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    # Primary key
    id = db.Column(db.Integer, primary_key=True)

    # Fields
    email = db.Column(db.String(120), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.email}>'
```

## Column Types and Constraints

### Common Column Types
```python
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text)
    published = db.Column(db.Boolean, default=False)
    view_count = db.Column(db.Integer, default=0)
    rating = db.Column(db.Float, default=0.0)
    published_at = db.Column(db.DateTime)
    metadata = db.Column(db.JSON)  # For JSON data
```

### Constraints
```python
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)  # DECIMAL type
    stock = db.Column(db.Integer, default=0, nullable=False)

    __table_args__ = (
        db.CheckConstraint('price >= 0', name='price_positive'),
        db.CheckConstraint('stock >= 0', name='stock_positive'),
    )
```

## Relationships

### One-to-Many
```python
class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

    # Relationship
    books = db.relationship('Book', backref='author', lazy='dynamic')

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))

    # Foreign key
    author_id = db.Column(db.Integer, db.ForeignKey('authors.id'))
```

### Many-to-Many
```python
# Association table
tags_posts = db.Table('tags_posts',
    db.Column('tag_id', db.Integer, db.ForeignKey('tags.id'), primary_key=True),
    db.Column('post_id', db.Integer, db.ForeignKey('posts.id'), primary_key=True)
)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))

    tags = db.relationship('Tag', secondary=tags_posts, backref='posts')

class Tag(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True)
```

### Self-Referential
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80))

    # Self-referential relationship (followers)
    followers = db.relationship(
        'User',
        secondary='followers',
        primaryjoin='User.id==followers.c.follower_id',
        secondaryjoin='User.id==followers.c.followed_id',
        backref='following'
    )

followers = db.Table('followers',
    db.Column('follower_id', db.Integer, db.ForeignKey('users.id')),
    db.Column('followed_id', db.Integer, db.ForeignKey('users.id'))
)
```

## Model Methods

### Instance Methods
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    password_hash = db.Column(db.String(255))

    def get_full_name(self):
        """Return user's full name"""
        return f"{self.first_name} {self.last_name}"

    def set_password(self, password):
        """Hash and store password"""
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify password"""
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)
```

### Class Methods
```python
class User(db.Model):
    email = db.Column(db.String(120), unique=True)

    @classmethod
    def find_by_email(cls, email):
        """Find user by email"""
        return cls.query.filter_by(email=email).first()

    @classmethod
    def create_user(cls, email, password):
        """Create new user with hashed password"""
        user = cls(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user
```

### Property Methods
```python
class Post(db.Model):
    content = db.Column(db.Text)
    created_at = db.Column(db.DateTime)

    @property
    def excerpt(self):
        """Return first 100 characters"""
        return self.content[:100] + '...' if len(self.content) > 100 else self.content

    @property
    def is_recent(self):
        """Check if post is less than 7 days old"""
        from datetime import datetime, timedelta
        return datetime.utcnow() - self.created_at < timedelta(days=7)
```

## Serialization

### to_dict Method
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120))
    created_at = db.Column(db.DateTime)

    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
```

### Excluding Sensitive Fields
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120))
    password_hash = db.Column(db.String(255))
    api_key = db.Column(db.String(100))

    def to_dict(self, include_sensitive=False):
        """Serialize with optional sensitive data"""
        data = {
            'id': self.id,
            'email': self.email
        }
        if include_sensitive:
            data['api_key'] = self.api_key
        return data
```

## Model Validation

### Before Insert/Update Hooks
```python
from sqlalchemy import event

class User(db.Model):
    email = db.Column(db.String(120))
    username = db.Column(db.String(80))

    def validate(self):
        """Validate model data"""
        if not self.email or '@' not in self.email:
            raise ValueError('Invalid email address')
        if len(self.username) < 3:
            raise ValueError('Username too short')

@event.listens_for(User, 'before_insert')
@event.listens_for(User, 'before_update')
def validate_user(mapper, connection, target):
    target.validate()
```

## Indexes for Performance

### Single Column Index
```python
class User(db.Model):
    email = db.Column(db.String(120), unique=True, index=True)
    created_at = db.Column(db.DateTime, index=True)
```

### Composite Index
```python
class Post(db.Model):
    user_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)

    __table_args__ = (
        db.Index('idx_user_date', 'user_id', 'created_at'),
    )
```

## Model Implementation Checklist

✅ Table name specified
✅ Primary key defined
✅ All required columns added
✅ Relationships configured
✅ Constraints applied
✅ Methods implement real logic
✅ Serialization methods added
✅ No hardcoded test values

## What NOT to Do

❌ Don't hardcode return values
❌ Don't add test-specific conditionals
❌ Don't leave stub methods
❌ Don't skip foreign keys
❌ Don't forget indexes for queried fields

✓ Implement real database operations
✓ Use actual field values
✓ Add proper relationships
✓ Include business logic

## Next Phase: Services

After models pass tests:
- Implement service layer for business logic
- Keep models focused on data
- Move complex operations to services
