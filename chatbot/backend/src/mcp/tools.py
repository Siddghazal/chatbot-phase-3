"""
MCP Tools implementation for Todo AI Chatbot
These tools connect the AI agent to the Todo services via the MCP server
"""
from typing import Dict, Any, Optional
from .server import MCPServer
from ..services.todo_service import TodoService


class MCPTodoTools:
    """
    Wrapper class for MCP tools that interact with Todo services
    """

    def __init__(self, todo_service_class):
        self.mcp_server = MCPServer(todo_service_class)

    def add_task(self, description: str, user_id: str) -> Dict[str, Any]:
        """
        Tool to add a new task
        """
        return self.mcp_server.add_task(description, user_id)

    def list_tasks(self, user_id: str, filter_completed: bool = False) -> Dict[str, Any]:
        """
        Tool to list all tasks for a user
        """
        return self.mcp_server.list_tasks(user_id, filter_completed)

    def update_task(self, task_id: str, user_id: str, description: Optional[str] = None, completed: Optional[bool] = None) -> Dict[str, Any]:
        """
        Tool to update an existing task
        """
        return self.mcp_server.update_task(task_id, user_id, description, completed)

    def complete_task(self, task_id: str, user_id: str) -> Dict[str, Any]:
        """
        Tool to mark a task as completed
        """
        return self.mcp_server.complete_task(task_id, user_id)

    def delete_task(self, task_id: str, user_id: str) -> Dict[str, Any]:
        """
        Tool to delete a task
        """
        return self.mcp_server.delete_task(task_id, user_id)

    def get_available_tools(self) -> Dict[str, callable]:
        """
        Get all available tools as a dictionary
        """
        return {
            'add_task': self.add_task,
            'list_tasks': self.list_tasks,
            'update_task': self.update_task,
            'complete_task': self.complete_task,
            'delete_task': self.delete_task
        }