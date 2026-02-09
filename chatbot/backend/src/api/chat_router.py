"""
Chat API Router for Todo AI Chatbot
Defines the chat endpoint
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
from pydantic import BaseModel
import os

# Try to load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # If python-dotenv is not installed, continue without loading .env
    pass

from ..services.todo_service import TodoService
from ..mcp.tools import MCPTodoTools
from ..services.chat_service import ChatService
from ..database.database import get_session
from sqlmodel import Session
from ..services.auth_service import auth_services
from ..models.user import User


router = APIRouter(prefix="", tags=["chat"])  # No prefix since we want /chat


from typing import Optional

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None  # Optional - if provided, continue existing conversation


@router.post("/chat", response_model=Dict[str, Any])
async def chat_endpoint(
    request: ChatRequest,
    current_user = Depends(auth_services.get_current_user)
):
    """
    Main chat endpoint that processes user messages and returns AI responses
    """
    try:
        user_id = current_user.id

        # Initialize components lazily inside the request handler
        mcp_tools = MCPTodoTools(TodoService)
        
        # Read API key from environment only when needed
        api_key = os.getenv("COHERE_API_KEY")

        # Import and create Cohere client only when the endpoint is called
        from ..agents.cohere_runner import CohereAgentRunner
        agent_runner = CohereAgentRunner(api_key=api_key, mcp_tools=mcp_tools)
        chat_service = ChatService(agent_runner=agent_runner)

        # Get or create conversation
        if request.conversation_id:
            conversation_id = request.conversation_id
        else:
            conversation = chat_service.create_or_get_conversation(user_id)
            conversation_id = conversation.id

        # Save user message
        user_message = chat_service.save_user_message(
            conversation_id=conversation_id,
            user_id=user_id,
            content=request.message
        )

        # Process the message through the AI agent
        result = await chat_service.process_chat_message(
            user_message=request.message,
            user_id=user_id,
            conversation_id=conversation_id
        )

        # Save the assistant response
        assistant_message = chat_service.save_assistant_message(
            conversation_id=conversation_id,
            user_id=user_id,
            content=result.get("response", "I couldn't process that request.")
        )

        # Return the response
        from datetime import datetime
        return {
            "conversation_id": conversation_id,
            "message_id": str(assistant_message.id),
            "response": result.get("response", "I couldn't process that request."),
            "timestamp": datetime.utcnow().isoformat(),
            "tool_calls": result.get("tool_calls", []),
            "success": result.get("success", True)
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log the error in a real application
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")