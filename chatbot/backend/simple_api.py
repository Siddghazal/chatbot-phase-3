from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from pydantic import BaseModel
import hashlib
import uuid
from datetime import datetime
import json
import os
from jose import jwt
from jose.exceptions import JWTError

# Create FastAPI app
app = FastAPI(
    title="Todo API",
    description="Simple Todo Management API",
    version="1.0.0"
)

# Security scheme for Bearer token
security = HTTPBearer()

# Secret key for JWT (in production, use environment variable)
SECRET_KEY = "your-secret-key-change-this-in-production"
ALGORITHM = "HS256"

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    created_at: str

class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoUpdate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    completed: bool
    user_id: str
    created_at: str
    updated_at: str

class AuthResponse(BaseModel):
    user: UserResponse

# File-based storage
USERS_FILE = "users.json"
TODOS_FILE = "todos.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

def load_todos():
    if os.path.exists(TODOS_FILE):
        with open(TODOS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_todos(todos):
    with open(TODOS_FILE, "w") as f:
        json.dump(todos, f)

# Initialize storage
users_db = load_users()
todos_db = load_todos()

# Password hashing utility
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return hash_password(plain_password) == hashed_password

# Create JWT token for user
def create_access_token(user_id: str) -> str:
    payload = {
        "user_id": user_id,
        "exp": datetime.now().timestamp() + 86400  # 24 hours
    }
    encoded_jwt = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# Verify JWT token and get user
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Check if user exists in db
        user = users_db.get(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return user
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

@app.get("/")
def root():
    return {"message": "Welcome to the Todo API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "todo-api"}

# User endpoints
@app.post("/api/v1/auth/signup", response_model=FullAuthResponse, status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreate):
    # Check if user already exists
    for user in users_db.values():
        if user['email'] == user_data.email:
            raise HTTPException(status_code=400, detail="Email already registered")

    # Create new user
    user_id = str(uuid.uuid4())
    hashed_password = hash_password(user_data.password)

    user = {
        "id": user_id,
        "email": user_data.email,
        "password_hash": hashed_password,
        "created_at": datetime.now().isoformat()
    }

    users_db[user_id] = user
    save_users(users_db)  # Persist to file

    # Create JWT token
    access_token = create_access_token(user_id)

    return FullAuthResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse(
            id=user["id"],
            email=user["email"],
            created_at=user["created_at"]
        )
    )

class FullAuthResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

@app.post("/api/v1/auth/signin", response_model=FullAuthResponse)
def signin(user_data: UserCreate):
    # Find user by email
    user = None
    for u in users_db.values():
        if u['email'] == user_data.email:
            user = u
            break

    if not user or not verify_password(user_data.password, user['password_hash']):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    # Create JWT token
    access_token = create_access_token(user["id"])

    return FullAuthResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse(
            id=user["id"],
            email=user["email"],
            created_at=user["created_at"]
        )
    )

@app.post("/api/v1/auth/signout")
def signout():
    return {"success": True}

# Todo endpoints
@app.get("/api/v1/todos")
def get_todos(current_user: dict = Depends(verify_token)):
    # Filter todos by authenticated user
    user_id = current_user["id"]
    user_todos = [todo for todo in todos_db.values() if todo["user_id"] == user_id]

    todos_list = []
    for todo in user_todos:
        todos_list.append(
            TodoResponse(
                id=todo["id"],
                title=todo["title"],
                description=todo["description"],
                completed=todo["completed"],
                user_id=todo["user_id"],
                created_at=todo["created_at"],
                updated_at=todo["updated_at"]
            )
        )
    return {"todos": todos_list, "pagination": {"total": len(todos_list), "limit": 50, "offset": 0}}

@app.post("/api/v1/todos", response_model=dict)
def create_todo(todo_data: TodoCreate, current_user: dict = Depends(verify_token)):
    todo_id = str(uuid.uuid4())
    user_id = current_user["id"]
    todo = {
        "id": todo_id,
        "title": todo_data.title,
        "description": todo_data.description,
        "completed": todo_data.completed,
        "user_id": user_id,  # Use the authenticated user's ID
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    todos_db[todo_id] = todo
    save_todos(todos_db)  # Persist to file

    return {
        "todo": TodoResponse(
            id=todo["id"],
            title=todo["title"],
            description=todo["description"],
            completed=todo["completed"],
            user_id=todo["user_id"],
            created_at=todo["created_at"],
            updated_at=todo["updated_at"]
        )
    }

@app.get("/api/v1/todos/{todo_id}")
def get_todo(todo_id: str, current_user: dict = Depends(verify_token)):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo = todos_db[todo_id]

    # Check if the todo belongs to the authenticated user
    if todo["user_id"] != current_user["id"]:
        raise HTTPException(status_code=403, detail="Not authorized to access this todo")

    return {
        "todo": TodoResponse(
            id=todo["id"],
            title=todo["title"],
            description=todo["description"],
            completed=todo["completed"],
            user_id=todo["user_id"],
            created_at=todo["created_at"],
            updated_at=todo["updated_at"]
        )
    }

@app.put("/api/v1/todos/{todo_id}")
def update_todo(todo_id: str, todo_data: TodoUpdate, current_user: dict = Depends(verify_token)):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo = todos_db[todo_id]

    # Check if the todo belongs to the authenticated user
    if todo["user_id"] != current_user["id"]:
        raise HTTPException(status_code=403, detail="Not authorized to update this todo")

    todo["title"] = todo_data.title
    todo["description"] = todo_data.description
    todo["completed"] = todo_data.completed
    todo["updated_at"] = datetime.now().isoformat()

    save_todos(todos_db)  # Persist to file

    return {
        "todo": TodoResponse(
            id=todo["id"],
            title=todo["title"],
            description=todo["description"],
            completed=todo["completed"],
            user_id=todo["user_id"],
            created_at=todo["created_at"],
            updated_at=todo["updated_at"]
        )
    }

@app.patch("/api/v1/todos/{todo_id}/toggle-complete")
def toggle_todo_complete(todo_id: str, current_user: dict = Depends(verify_token)):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo = todos_db[todo_id]

    # Check if the todo belongs to the authenticated user
    if todo["user_id"] != current_user["id"]:
        raise HTTPException(status_code=403, detail="Not authorized to update this todo")

    todo["completed"] = not todo["completed"]
    todo["updated_at"] = datetime.now().isoformat()

    save_todos(todos_db)  # Persist to file

    return {
        "todo": TodoResponse(
            id=todo["id"],
            title=todo["title"],
            description=todo["description"],
            completed=todo["completed"],
            user_id=todo["user_id"],
            created_at=todo["created_at"],
            updated_at=todo["updated_at"]
        )
    }

@app.delete("/api/v1/todos/{todo_id}")
def delete_todo(todo_id: str, current_user: dict = Depends(verify_token)):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo = todos_db[todo_id]

    # Check if the todo belongs to the authenticated user
    if todo["user_id"] != current_user["id"]:
        raise HTTPException(status_code=403, detail="Not authorized to delete this todo")

    del todos_db[todo_id]
    save_todos(todos_db)  # Persist to file

    return {"detail": "Todo deleted successfully"}