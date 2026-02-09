# API Contract: Todo Management Service

## Base URL
`/api/v1`

## Authentication
All endpoints require authentication via session cookie or Bearer token provided by Better Auth.

## Error Format
All error responses follow this format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {}
  }
}
```

## Endpoints

### User Authentication

#### POST /auth/signup
Register a new user account.

Request Body:
```json
{
  "email": "user@example.com",
  "password": "secure_password_123"
}
```

Response (201 Created):
```json
{
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "createdAt": "2023-01-01T00:00:00Z"
  }
}
```

#### POST /auth/signin
Sign in to existing account.

Request Body:
```json
{
  "email": "user@example.com",
  "password": "secure_password_123"
}
```

Response (200 OK):
```json
{
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "createdAt": "2023-01-01T00:00:00Z"
  }
}
```

#### POST /auth/signout
Sign out of current session.

Response (200 OK):
```json
{
  "success": true
}
```

### Todo Management

#### GET /todos
Retrieve all todos for the authenticated user.

Query Parameters:
- `completed` (optional): Filter by completion status (true/false)
- `limit` (optional): Limit number of results (default: 50, max: 100)
- `offset` (optional): Offset for pagination (default: 0)

Response (200 OK):
```json
{
  "todos": [
    {
      "id": "uuid-string",
      "title": "Buy groceries",
      "description": "Milk, bread, eggs",
      "completed": false,
      "userId": "user-uuid",
      "createdAt": "2023-01-01T00:00:00Z",
      "updatedAt": "2023-01-01T00:00:00Z"
    }
  ],
  "pagination": {
    "total": 1,
    "limit": 50,
    "offset": 0
  }
}
```

#### POST /todos
Create a new todo for the authenticated user.

Request Body:
```json
{
  "title": "New todo title",
  "description": "Optional description",
  "completed": false
}
```

Response (201 Created):
```json
{
  "todo": {
    "id": "uuid-string",
    "title": "New todo title",
    "description": "Optional description",
    "completed": false,
    "userId": "user-uuid",
    "createdAt": "2023-01-01T00:00:00Z",
    "updatedAt": "2023-01-01T00:00:00Z"
  }
}
```

#### GET /todos/{id}
Retrieve a specific todo by ID.

Path Parameters:
- `id`: Todo UUID

Response (200 OK):
```json
{
  "todo": {
    "id": "uuid-string",
    "title": "Todo title",
    "description": "Todo description",
    "completed": false,
    "userId": "user-uuid",
    "createdAt": "2023-01-01T00:00:00Z",
    "updatedAt": "2023-01-01T00:00:00Z"
  }
}
```

#### PUT /todos/{id}
Update an existing todo.

Path Parameters:
- `id`: Todo UUID

Request Body:
```json
{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

Response (200 OK):
```json
{
  "todo": {
    "id": "uuid-string",
    "title": "Updated title",
    "description": "Updated description",
    "completed": true,
    "userId": "user-uuid",
    "createdAt": "2023-01-01T00:00:00Z",
    "updatedAt": "2023-01-01T00:00:00Z"
  }
}
```

#### PATCH /todos/{id}/toggle-complete
Toggle the completion status of a todo.

Path Parameters:
- `id`: Todo UUID

Response (200 OK):
```json
{
  "todo": {
    "id": "uuid-string",
    "title": "Todo title",
    "description": "Todo description",
    "completed": true,
    "userId": "user-uuid",
    "createdAt": "2023-01-01T00:00:00Z",
    "updatedAt": "2023-01-01T00:00:00Z"
  }
}
```

#### DELETE /todos/{id}
Delete a specific todo.

Path Parameters:
- `id`: Todo UUID

Response (204 No Content)
```

## Error Responses

### 400 Bad Request
- Request body validation failed
- Invalid query parameters

### 401 Unauthorized
- User not authenticated
- Invalid/expired session token

### 403 Forbidden
- User attempting to access another user's todos
- Insufficient permissions

### 404 Not Found
- Requested resource does not exist

### 500 Internal Server Error
- Unexpected server error occurred