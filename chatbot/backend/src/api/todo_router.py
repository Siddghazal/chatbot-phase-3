from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List, Optional
from ..database.database import get_session
from ..models.todo import Todo, TodoBase
from ..services.todo_service import TodoService
from ..services.auth_service import auth_services
from pydantic import BaseModel


router = APIRouter(prefix="/todos", tags=["Todos"])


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

    class Config:
        from_attributes = True


class TodoListResponse(BaseModel):
    todos: List[TodoResponse]
    pagination: dict


class TodoSingleResponse(BaseModel):
    todo: TodoResponse


@router.get("", response_model=TodoListResponse)
def get_todos(
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    limit: int = Query(50, ge=1, le=100, description="Limit number of results"),
    offset: int = Query(0, ge=0, description="Offset for pagination"),
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Retrieve all todos for the authenticated user."""
    todos = TodoService.get_todos(
        session=session,
        user_id=current_user.id,
        completed=completed,
        limit=limit,
        offset=offset
    )

    # Convert to response format
    todo_responses = [
        TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            user_id=todo.user_id,
            created_at=str(todo.created_at),
            updated_at=str(todo.updated_at)
        )
        for todo in todos
    ]

    return TodoListResponse(
        todos=todo_responses,
        pagination={
            "total": len(todos),
            "limit": limit,
            "offset": offset
        }
    )


@router.post("", response_model=TodoSingleResponse)
def create_todo(
    todo_data: TodoCreate,
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Create a new todo for the authenticated user."""
    # Create TodoBase instance from the input data
    todo_base = TodoBase(
        title=todo_data.title,
        description=todo_data.description,
        completed=todo_data.completed,
        user_id=current_user.id
    )

    todo = TodoService.create_todo(
        session=session,
        user_id=current_user.id,
        todo_data=todo_base
    )

    return TodoSingleResponse(
        todo=TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            user_id=todo.user_id,
            created_at=str(todo.created_at),
            updated_at=str(todo.updated_at)
        )
    )


@router.get("/{todo_id}", response_model=TodoSingleResponse)
def get_todo(
    todo_id: str,
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Retrieve a specific todo by ID."""
    todo = TodoService.get_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id
    )

    return TodoSingleResponse(
        todo=TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            user_id=todo.user_id,
            created_at=str(todo.created_at),
            updated_at=str(todo.updated_at)
        )
    )


@router.put("/{todo_id}", response_model=TodoSingleResponse)
def update_todo(
    todo_id: str,
    todo_data: TodoUpdate,
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Update an existing todo."""
    # Create TodoBase instance from the input data
    todo_base = TodoBase(
        title=todo_data.title,
        description=todo_data.description,
        completed=todo_data.completed,
        user_id=current_user.id
    )

    todo = TodoService.update_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id,
        todo_data=todo_base
    )

    return TodoSingleResponse(
        todo=TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            user_id=todo.user_id,
            created_at=str(todo.created_at),
            updated_at=str(todo.updated_at)
        )
    )


@router.patch("/{todo_id}/toggle-complete", response_model=TodoSingleResponse)
def toggle_todo_complete(
    todo_id: str,
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Toggle the completion status of a todo."""
    todo = TodoService.toggle_todo_completion(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id
    )

    return TodoSingleResponse(
        todo=TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            user_id=todo.user_id,
            created_at=str(todo.created_at),
            updated_at=str(todo.updated_at)
        )
    )


@router.delete("/{todo_id}")
def delete_todo(
    todo_id: str,
    session: Session = Depends(get_session),
    current_user=Depends(auth_services.get_current_user)
):
    """Delete a specific todo."""
    TodoService.delete_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id
    )

    return {"detail": "Todo deleted successfully"}