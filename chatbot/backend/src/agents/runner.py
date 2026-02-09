"""
AI Agent Runner for Todo AI Chatbot
Handles the execution of the AI agent with MCP tools
This is a base/placeholder class that can be extended for different LLM providers
"""
import asyncio
from typing import Dict, Any, List
from abc import ABC, abstractmethod
from .config import AGENT_INSTRUCTIONS
from ..mcp.tools import MCPTodoTools
from ..services.todo_service import TodoService


class BaseAgentRunner(ABC):
    """
    Abstract base class for AI agent runners
    """

    def __init__(self, api_key: str, mcp_tools: MCPTodoTools):
        self.mcp_tools = mcp_tools

    @abstractmethod
    async def run_agent(self, user_message: str, user_id: str, conversation_history: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Run the AI agent with the user's message and return a response
        """
        pass


# Keeping the class name as AgentRunner for backward compatibility
class AgentRunner(BaseAgentRunner):
    """
    Placeholder AgentRunner class - actual implementation should be CohereAgentRunner
    This class exists for backward compatibility but should not be used for actual chat functionality
    """

    def __init__(self, api_key: str, mcp_tools: MCPTodoTools):
        super().__init__(api_key, mcp_tools)
        # This is a placeholder - actual implementation should use CohereAgentRunner

    async def run_agent(self, user_message: str, user_id: str, conversation_history: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Placeholder method - should not be called in the new implementation
        """
        return {
            "response": "This is a placeholder implementation. Use CohereAgentRunner instead.",
            "tool_calls": [],
            "success": False
        }