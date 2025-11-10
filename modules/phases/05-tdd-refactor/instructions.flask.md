# TDD Refactor Phase: Improving Flask Code

## Phase Focus: Code Quality Improvements

You are in the **REFACTOR** phase - improving code while keeping tests green.

🎯 **Improve without breaking** - refactor with test safety net

## Refactoring Rules

### Golden Rules
✓ Tests must stay green during refactoring
✓ Don't add new features during refactoring
✓ Make small, incremental changes
✓ Run tests after each change
✓ Improve design, readability, and performance

### What to Refactor
- Duplicated code
- Long functions/methods
- Complex conditionals
- Poor naming
- Tight coupling
- Code smells

## Common Flask Refactoring Patterns

### Extract Service Layer

**Before: Fat Route Handler**
```python
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    # Validation in route
    if not data.get('email') or '@' not in data['email']:
        return jsonify({'error': 'Invalid email'}), 400

    # Business logic in route
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email exists'}), 400

    # Database operations in route
    user = User(email=data['email'])
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()

    return jsonify(user.to_dict()), 201
```

**After: Thin Route with Service**
```python
@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    try:
        user = user_service.create_user(
            email=data['email'],
            password=data['password']
        )
        return jsonify(user.to_dict()), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
```

### Extract Validation Logic

**Before: Inline Validation**
```python
@bp.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json()

    if not data.get('title') or len(data['title']) < 5:
        return jsonify({'error': 'Title too short'}), 400

    if not data.get('content') or len(data['content']) < 20:
        return jsonify({'error': 'Content too short'}), 400

    # Create post...
```

**After: Validator Function**
```python
def validate_post_data(data):
    """Validate post creation data"""
    errors = []

    if not data.get('title') or len(data['title']) < 5:
        errors.append('Title must be at least 5 characters')

    if not data.get('content') or len(data['content']) < 20:
        errors.append('Content must be at least 20 characters')

    if errors:
        raise ValidationError(errors)

@bp.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json()

    try:
        validate_post_data(data)
        post = post_service.create_post(**data)
        return jsonify(post.to_dict()), 201
    except ValidationError as e:
        return jsonify({'errors': e.errors}), 400
```

### Reduce Duplication with Decorators

**Before: Repeated Auth Checks**
```python
@bp.route('/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({'error': 'No token'}), 401

    try:
        user = verify_token(token)
    except:
        return jsonify({'error': 'Invalid token'}), 401

    # Update post...

@bp.route('/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({'error': 'No token'}), 401

    try:
        user = verify_token(token)
    except:
        return jsonify({'error': 'Invalid token'}), 401

    # Delete post...
```

**After: Auth Decorator**
```python
from functools import wraps

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'No token'}), 401

        try:
            user = verify_token(token)
            return f(user=user, *args, **kwargs)
        except:
            return jsonify({'error': 'Invalid token'}), 401

    return decorated

@bp.route('/posts/<int:post_id>', methods=['PUT'])
@require_auth
def update_post(user, post_id):
    # Update post with user...

@bp.route('/posts/<int:post_id>', methods=['DELETE'])
@require_auth
def delete_post(user, post_id):
    # Delete post with user...
```

### Extract Helper Functions

**Before: Complex Query Logic in Route**
```python
@bp.route('/users/<int:user_id>/stats')
def user_stats(user_id):
    post_count = Post.query.filter_by(user_id=user_id).count()
    total_views = db.session.query(
        db.func.sum(Post.view_count)
    ).filter_by(user_id=user_id).scalar() or 0
    avg_rating = db.session.query(
        db.func.avg(Post.rating)
    ).filter_by(user_id=user_id).scalar() or 0.0

    return jsonify({
        'post_count': post_count,
        'total_views': total_views,
        'average_rating': float(avg_rating)
    })
```

**After: Service Method**
```python
# In user_service.py
def get_user_stats(user_id):
    """Calculate user statistics"""
    return {
        'post_count': Post.query.filter_by(user_id=user_id).count(),
        'total_views': db.session.query(
            db.func.sum(Post.view_count)
        ).filter_by(user_id=user_id).scalar() or 0,
        'average_rating': float(
            db.session.query(db.func.avg(Post.rating))
            .filter_by(user_id=user_id).scalar() or 0.0
        )
    }

# In routes
@bp.route('/users/<int:user_id>/stats')
def user_stats(user_id):
    stats = user_service.get_user_stats(user_id)
    return jsonify(stats)
```

## Model Refactoring

### Extract Reusable Model Logic

**Before: Repeated Serialization**
```python
class User(db.Model):
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Post(db.Model):
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
```

**After: Base Model Mixin**
```python
class TimestampMixin:
    """Mixin for common timestamp fields"""
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def _base_dict(self):
        """Common serialization fields"""
        return {
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class User(db.Model, TimestampMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120))

    def to_dict(self):
        data = {'id': self.id, 'email': self.email}
        data.update(self._base_dict())
        return data

class Post(db.Model, TimestampMixin):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))

    def to_dict(self):
        data = {'id': self.id, 'title': self.title}
        data.update(self._base_dict())
        return data
```

## Naming Improvements

### Better Variable Names

**Before: Unclear Names**
```python
def process(d):
    u = User.query.get(d['uid'])
    p = Post(t=d['t'], c=d['c'], u=u.id)
    db.session.add(p)
    db.session.commit()
    return p
```

**After: Clear Names**
```python
def create_post_for_user(post_data):
    user = User.query.get(post_data['user_id'])
    post = Post(
        title=post_data['title'],
        content=post_data['content'],
        user_id=user.id
    )
    db.session.add(post)
    db.session.commit()
    return post
```

## Error Handling Improvements

### Consistent Error Responses

**Before: Inconsistent Errors**
```python
@bp.route('/users/<int:user_id>')
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return "Not found", 404  # String response

@bp.route('/posts/<int:post_id>')
def get_post(post_id):
    post = Post.query.get(post_id)
    if not post:
        return {'error': 'Post not found'}, 404  # Dict response
```

**After: Consistent Error Handler**
```python
@bp.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

@bp.route('/users/<int:user_id>')
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@bp.route('/posts/<int:post_id>')
def get_post(post_id):
    post = Post.query.get_or_404(post_id)
    return jsonify(post.to_dict())
```

## Performance Improvements

### N+1 Query Problem

**Before: N+1 Queries**
```python
@bp.route('/users')
def list_users():
    users = User.query.all()
    return jsonify([
        {
            'id': u.id,
            'email': u.email,
            'post_count': len(u.posts)  # Triggers query per user!
        }
        for u in users
    ])
```

**After: Eager Loading**
```python
from sqlalchemy.orm import joinedload

@bp.route('/users')
def list_users():
    users = User.query.options(joinedload(User.posts)).all()
    return jsonify([
        {
            'id': u.id,
            'email': u.email,
            'post_count': len(u.posts)  # Already loaded!
        }
        for u in users
    ])
```

## Refactoring Checklist

✅ Tests still passing
✅ No new features added
✅ Code more readable
✅ Duplication reduced
✅ Functions focused and small
✅ Better naming
✅ Consistent error handling
✅ Performance improved

## What NOT to Do

❌ Don't break tests during refactoring
❌ Don't add new features
❌ Don't refactor without tests
❌ Don't make big changes at once
❌ Don't skip running tests

✓ Make small improvements
✓ Keep tests green
✓ Improve incrementally
✓ Focus on code quality

## Next Phase: Integration/Documentation

After refactoring:
- Ensure all components work together
- Document changes
- Prepare for commit
