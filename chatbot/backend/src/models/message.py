from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import uuid


class MessageBase(SQLModel):
    conversation_id: str = Field(index=True)
    user_id: str = Field(index=True)
    role: str  # 'user' or 'assistant'
    content: str


class Message(MessageBase, table=True):
    """
    Represents individual chat messages within a conversation
    """
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class MessageRead(MessageBase):
    id: str
    created_at: datetime