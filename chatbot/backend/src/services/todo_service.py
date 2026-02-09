from sqlmodel import Session, select, and_
from fastapi import HTTPException
from typing import List, Optional
from uuid import uuid4
from datetime import datetime, timezone
from ..models.todo import Todo, TodoBase
from ..models.user import User
from ..database.database import get_session


class TodoService:
    @staticmethod
    def create_todo(session: Session, user_id: str, todo_data: TodoBase) -> Todo:
        """Create a new todo for a user"""
        # Verify user exists
        user = session.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        # Create the todo
        todo = Todo(
            title=todo_data.title,
            description=todo_data.description,
            completed=todo_data.completed,
            user_id=user_id
        )

        session.add(todo)
        session.commit()
        session.refresh(todo)

        return todo

    @staticmethod
    def get_todos(session: Session, user_id: str, completed: Optional[bool] = None,
                  limit: int = 50, offset: int = 0) -> List[Todo]:
        """Get all todos for a user with optional filters"""
        # Build query based on filters
        query = select(Todo).where(Todo.user_id == user_id)

        if completed is not None:
            query = query.where(Todo.completed == completed)

        # Apply pagination
        query = query.offset(offset).limit(limit)

        todos = session.exec(query).all()
        return todos

    @staticmethod
    def get_todo(session: Session, todo_id: str, user_id: str) -> Todo:
        """Get a specific todo by ID for a user"""
        statement = select(Todo).where(and_(Todo.id == todo_id, Todo.user_id == user_id))
        todo = session.exec(statement).first()

        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        return todo

    @staticmethod
    def update_todo(session: Session, todo_id: str, user_id: str, todo_data: TodoBase) -> Todo:
        """Update an existing todo"""
        todo = TodoService.get_todo(session, todo_id, user_id)

        # Update the fields
        todo.title = todo_data.title
        todo.description = todo_data.description
        todo.completed = todo_data.completed
        todo.updated_at = datetime.now(timezone.utc)

        session.add(todo)
        session.commit()
        session.refresh(todo)

        return todo

    @staticmethod
    def toggle_todo_completion(session: Session, todo_id: str, user_id: str) -> Todo:
        """Toggle the completion status of a todo"""
        todo = TodoService.get_todo(session, todo_id, user_id)

        # Toggle completion status
        todo.completed = not todo.completed
        todo.updated_at = datetime.now(timezone.utc)

        session.add(todo)
        session.commit()
        session.refresh(todo)

        return todo

    @staticmethod
    def delete_todo(session: Session, todo_id: str, user_id: str):
        """Delete a specific todo"""
        todo = TodoService.get_todo(session, todo_id, user_id)

        session.delete(todo)
        session.commit()