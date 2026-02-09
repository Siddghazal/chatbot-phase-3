"""
Chat Service for Todo AI Chatbot
Handles chat-related business logic
"""
from typing import List, Dict, Any
from sqlmodel import Session, select
from datetime import datetime
from ..models.conversation import Conversation, ConversationBase
from ..models.message import Message, MessageBase
from ..database.database import get_session
from ..agents.runner import AgentRunner
from ..agents.cohere_runner import CohereAgentRunner


class ChatService:
    """
    Service class for handling chat functionality
    """

    def __init__(self, agent_runner: object):
        self.agent_runner = agent_runner

    def create_or_get_conversation(self, user_id: str) -> Conversation:
        """
        Create a new conversation or return an existing one
        """
        with next(get_session()) as session:
            # For now, create a new conversation each time
            # In a real implementation, you might want to retrieve existing ones
            conversation = Conversation(user_id=user_id)
            session.add(conversation)
            session.commit()
            session.refresh(conversation)
            return conversation

    def get_conversation_messages(self, conversation_id: str) -> List[Message]:
        """
        Get all messages for a specific conversation
        """
        with next(get_session()) as session:
            statement = select(Message).where(Message.conversation_id == conversation_id).order_by(Message.created_at)
            messages = session.exec(statement).all()
            return messages

    def save_user_message(self, conversation_id: str, user_id: str, content: str) -> Message:
        """
        Save a user message to the database
        """
        with next(get_session()) as session:
            message = Message(
                conversation_id=conversation_id,
                user_id=user_id,
                role='user',
                content=content
            )
            session.add(message)
            session.commit()
            session.refresh(message)
            return message

    def save_assistant_message(self, conversation_id: str, user_id: str, content: str) -> Message:
        """
        Save an assistant message to the database
        """
        with next(get_session()) as session:
            message = Message(
                conversation_id=conversation_id,
                user_id=user_id,
                role='assistant',
                content=content
            )
            session.add(message)
            session.commit()
            session.refresh(message)
            return message

    def get_recent_conversation_history(self, conversation_id: str, limit: int = 10) -> List[Dict[str, str]]:
        """
        Get recent conversation history formatted for the AI agent
        """
        with next(get_session()) as session:
            statement = select(Message).where(
                Message.conversation_id == conversation_id
            ).order_by(Message.created_at.desc()).limit(limit)

            messages = session.exec(statement).all()
            # Reverse to get chronological order (oldest first)
            messages.reverse()

            return [{"role": msg.role, "content": msg.content} for msg in messages]

    async def process_chat_message(self, user_message: str, user_id: str, conversation_id: str) -> Dict[str, Any]:
        """
        Process a chat message by running it through the AI agent
        """
        try:
            # Get conversation history
            conversation_history = self.get_recent_conversation_history(conversation_id)

            # Run the agent
            result = await self.agent_runner.run_agent(
                user_message=user_message,
                user_id=user_id,
                conversation_history=conversation_history
            )

            return result
        except Exception as e:
            return {
                "response": f"I'm sorry, I encountered an error: {str(e)}",
                "tool_calls": [],
                "success": False
            }