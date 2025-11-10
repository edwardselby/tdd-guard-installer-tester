# TDD Green Phase: Flask Service Layer

## Phase Focus: Implementing Business Logic

You are in the **GREEN** phase - implementing service layer to make tests pass.

🎯 **Write real business logic** - no fake implementations, actual operations

## Service Layer Purpose

### Separation of Concerns
- **Routes:** Handle HTTP (request/response)
- **Services:** Business logic and orchestration
- **Models:** Data persistence

### Why Service Layer?
✓ Reusable logic across multiple routes
✓ Easier to test business rules
✓ Cleaner route handlers
✓ Better separation of concerns

## Service Implementation Rules

### ❌ BLOCKED: Fake Service Implementations

**Hardcoded Return Values:**
```python
# ❌ BLOCKED
def create_user(email, password):
    return {"id": 1, "email": "fake@example.com"}  # Always same result
```

**Stub Methods:**
```python
# ❌ BLOCKED
def authenticate_user(email, password):
    pass  # Does nothing
    return True  # Always succeeds
```

**Test-Specific Logic:**
```python
# ❌ BLOCKED
def get_user(user_id):
    if user_id == 999:  # Test-specific check
        return None
    return {"id": user_id}
```

### ✅ ALLOWED: Real Service Implementations

**Real Database Operations:**
```python
# ✅ ALLOWED
def create_user(email, password):
    from app.models import User
    user = User(email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user
```

**Real Authentication:**
```python
# ✅ ALLOWED
def authenticate_user(email, password):
    from app.models import User
    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        return user
    return None
```

**Real Query Logic:**
```python
# ✅ ALLOWED
def get_user(user_id):
    from app.models import User
    return User.query.get(user_id)
```

## Basic Service Structure

### User Service Example
```python
# app/services/user_service.py
from app import db
from app.models import User
from sqlalchemy.exc import IntegrityError

def create_user(email, username, password):
    """Create new user"""
    # Validation
    if not email or '@' not in email:
        raise ValueError('Invalid email address')

    if len(password) < 8:
        raise ValueError('Password too short')

    # Check uniqueness
    if User.query.filter_by(email=email).first():
        raise ValueError('Email already exists')

    # Create user
    user = User(email=email, username=username)
    user.set_password(password)

    try:
        db.session.add(user)
        db.session.commit()
        return user
    except IntegrityError:
        db.session.rollback()
        raise ValueError('User creation failed')

def get_user(user_id):
    """Get user by ID"""
    user = User.query.get(user_id)
    if not user:
        raise ValueError('User not found')
    return user

def list_users(page=1, per_page=20):
    """List users with pagination"""
    return User.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

def update_user(user_id, **kwargs):
    """Update user fields"""
    user = get_user(user_id)

    allowed_fields = ['username', 'email']
    for key, value in kwargs.items():
        if key in allowed_fields:
            setattr(user, key, value)

    db.session.commit()
    return user

def delete_user(user_id):
    """Delete user"""
    user = get_user(user_id)
    db.session.delete(user)
    db.session.commit()
```

## Service Patterns

### Validation in Services
```python
def create_post(user_id, title, content):
    """Create new post with validation"""
    # Validate user exists
    user = User.query.get(user_id)
    if not user:
        raise ValueError('User not found')

    # Validate content
    if not title or len(title) < 5:
        raise ValueError('Title too short')

    if not content or len(content) < 20:
        raise ValueError('Content too short')

    # Create post
    post = Post(
        user_id=user_id,
        title=title,
        content=content
    )
    db.session.add(post)
    db.session.commit()
    return post
```

### Transaction Management
```python
def transfer_ownership(post_id, new_owner_id):
    """Transfer post ownership atomically"""
    try:
        # Get entities
        post = Post.query.get(post_id)
        if not post:
            raise ValueError('Post not found')

        new_owner = User.query.get(new_owner_id)
        if not new_owner:
            raise ValueError('User not found')

        # Update ownership
        old_owner_id = post.user_id
        post.user_id = new_owner_id

        # Log transfer (example)
        transfer_log = TransferLog(
            post_id=post_id,
            from_user=old_owner_id,
            to_user=new_owner_id
        )
        db.session.add(transfer_log)

        # Commit transaction
        db.session.commit()
        return post

    except Exception as e:
        db.session.rollback()
        raise ValueError(f'Transfer failed: {str(e)}')
```

### Complex Business Logic
```python
def calculate_user_stats(user_id):
    """Calculate user statistics"""
    user = User.query.get(user_id)
    if not user:
        raise ValueError('User not found')

    # Real calculations
    post_count = Post.query.filter_by(user_id=user_id).count()
    total_views = db.session.query(
        db.func.sum(Post.view_count)
    ).filter_by(user_id=user_id).scalar() or 0

    avg_rating = db.session.query(
        db.func.avg(Post.rating)
    ).filter_by(user_id=user_id).scalar() or 0.0

    return {
        'post_count': post_count,
        'total_views': total_views,
        'average_rating': float(avg_rating)
    }
```

## Authentication Service

### Login/Logout Logic
```python
# app/services/auth_service.py
from app.models import User
from datetime import datetime, timedelta
import jwt
import os

def authenticate(email, password):
    """Authenticate user and return token"""
    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        raise ValueError('Invalid credentials')

    if not user.is_active:
        raise ValueError('Account is disabled')

    # Update last login
    user.last_login = datetime.utcnow()
    db.session.commit()

    # Generate token
    token = generate_token(user.id)
    return {'user': user, 'token': token}

def generate_token(user_id):
    """Generate JWT token"""
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(hours=24),
        'iat': datetime.utcnow()
    }
    return jwt.encode(
        payload,
        os.environ.get('SECRET_KEY'),
        algorithm='HS256'
    )

def verify_token(token):
    """Verify JWT token and return user"""
    try:
        payload = jwt.decode(
            token,
            os.environ.get('SECRET_KEY'),
            algorithms=['HS256']
        )
        user_id = payload['user_id']
        return User.query.get(user_id)
    except jwt.ExpiredSignatureError:
        raise ValueError('Token expired')
    except jwt.InvalidTokenError:
        raise ValueError('Invalid token')
```

## Error Handling in Services

### Custom Exceptions
```python
# app/exceptions.py
class ServiceError(Exception):
    """Base service exception"""
    pass

class ValidationError(ServiceError):
    """Validation error"""
    pass

class NotFoundError(ServiceError):
    """Resource not found"""
    pass

class UnauthorizedError(ServiceError):
    """Unauthorized access"""
    pass
```

### Using Custom Exceptions
```python
from app.exceptions import ValidationError, NotFoundError

def update_post(post_id, user_id, **kwargs):
    """Update post with authorization check"""
    post = Post.query.get(post_id)
    if not post:
        raise NotFoundError(f'Post {post_id} not found')

    # Authorization check
    if post.user_id != user_id:
        raise UnauthorizedError('Not authorized to update this post')

    # Validation
    if 'title' in kwargs and len(kwargs['title']) < 5:
        raise ValidationError('Title too short')

    # Update
    for key, value in kwargs.items():
        setattr(post, key, value)

    db.session.commit()
    return post
```

## Service Testing Best Practices

### Keep Services Testable
```python
# ✓ Good: Pure business logic
def calculate_discount(price, user_tier):
    """Calculate discount based on tier"""
    discounts = {'bronze': 0.05, 'silver': 0.10, 'gold': 0.15}
    discount_rate = discounts.get(user_tier, 0)
    return price * (1 - discount_rate)

# ✗ Avoid: Mixing concerns
def calculate_discount(request):
    """Harder to test - requires Flask request"""
    price = request.json.get('price')
    user_id = request.json.get('user_id')
    # ... database calls, etc.
```

## Service Checklist

✅ Real database operations
✅ Proper validation logic
✅ Error handling with exceptions
✅ Transaction management
✅ No hardcoded values
✅ No test-specific conditionals
✅ Reusable across routes

## What NOT to Do

❌ Don't hardcode return values
❌ Don't skip validation
❌ Don't leave stub methods
❌ Don't mix HTTP concerns with business logic
❌ Don't forget transaction rollback on errors

✓ Implement real business rules
✓ Use actual database queries
✓ Handle errors properly
✓ Keep services focused

## Next Phase: Integration

After services pass tests:
- Wire services to routes
- Complete request/response flow
- Test end-to-end functionality
