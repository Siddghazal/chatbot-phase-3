# Data Model: Phase II Todo Web Application

## Entity: User

### Fields
- `id`: UUID (Primary Key, auto-generated)
- `email`: String (Unique, indexed, required)
- `password_hash`: String (Required, hashed)
- `created_at`: DateTime (Auto-generated)
- `updated_at`: DateTime (Auto-generated, updated on change)

### Relationships
- One-to-many with Todo entity (user has many todos)

### Validation Rules
- Email must be valid email format
- Email must be unique across all users
- Password must meet minimum security requirements (handled by Better Auth)

## Entity: Todo

### Fields
- `id`: UUID (Primary Key, auto-generated)
- `title`: String (Required, max 255 characters)
- `description`: Text (Optional)
- `completed`: Boolean (Default: false)
- `user_id`: UUID (Foreign Key to User, required)
- `created_at`: DateTime (Auto-generated)
- `updated_at`: DateTime (Auto-generated, updated on change)

### Relationships
- Many-to-one with User entity (todo belongs to one user)

### Validation Rules
- Title must not be empty
- User must exist when creating todo
- User can only access their own todos

## Database Schema

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE todos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_todos_user_id ON todos(user_id);
CREATE INDEX idx_users_email ON users(email);
```

## State Transitions

### Todo State Transitions
- `pending` → `completed` (when user marks todo as complete)
- `completed` → `pending` (when user unmarks todo as complete)

## Constraints

- Foreign key constraint: todos.user_id references users.id
- Cascade delete: When user is deleted, all their todos are deleted
- Unique constraint: emails must be unique across users
- Not null constraints: Required fields cannot be null