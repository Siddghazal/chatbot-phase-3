from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional
import uuid

class TodoBase(SQLModel):
    title: str = Field(default=None, nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    user_id: str = Field(default=None, foreign_key="user.id")


class Todo(TodoBase, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))