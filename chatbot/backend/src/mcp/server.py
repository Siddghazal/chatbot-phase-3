"""
MCP Server implementation for Todo AI Chatbot
This implements a basic MCP-like server for the AI agent to interact with Todo services
"""
from typing import Dict, Any, Callable
from ..services.todo_service import TodoService
from ..models.todo import Todo, TodoBase
from ..database.database import get_session
from sqlmodel import Session


class MCPServer:
    """
    MCP Server that exposes Todo operations as tools for the AI agent
    """

    def __init__(self, todo_service_class):
        self.todo_service_class = todo_service_class
        self.tools: Dict[str, Callable] = {}
        self._register_tools()

    def _register_tools(self):
        """Register all available MCP tools"""
        self.tools = {
            "add_task": self.add_task,
            "list_tasks": self.list_tasks,
            "update_task": self.update_task,
            "complete_task": self.complete_task,
            "delete_task": self.delete_task
        }

    def add_task(self, description: str, user_id: str) -> Dict[str, Any]:
        """
        Add a new task via the existing Todo service
        """
        try:
            with next(get_session()) as session:
                # Create TodoBase object for the new todo
                todo_data = TodoBase(
                    title=description,
                    description=description,
                    completed=False,
                    user_id=user_id
                )

                # Call the actual TodoService method
                new_todo = self.todo_service_class.create_todo(session, user_id, todo_data)

                return {
                    "success": True,
                    "task": new_todo.dict() if hasattr(new_todo, 'dict') else new_todo.__dict__,
                    "message": f"Successfully added '{description}' to your todo list"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to add task: {str(e)}"
            }

    def list_tasks(self, user_id: str, filter_completed: bool = False) -> Dict[str, Any]:
        """
        List all tasks for the user via the existing Todo service
        """
        try:
            with next(get_session()) as session:
                # Get all todos for the user using the existing service
                # Note: The actual service method takes optional completed filter
                completed_filter = None
                if filter_completed:
                    completed_filter = True

                todos = self.todo_service_class.get_todos(session, user_id, completed=completed_filter)

                return {
                    "success": True,
                    "tasks": [todo.dict() if hasattr(todo, 'dict') else todo.__dict__ for todo in todos],
                    "count": len(todos)
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to list tasks: {str(e)}"
            }

    def update_task(self, task_id: str, user_id: str, description: str = None, completed: bool = None) -> Dict[str, Any]:
        """
        Update an existing task via the existing Todo service
        """
        try:
            with next(get_session()) as session:
                # First, get the existing todo to verify user ownership and get current data
                try:
                    existing_todo = self.todo_service_class.get_todo(session, task_id, user_id)
                except Exception:
                    return {
                        "success": False,
                        "message": "Task not found or you don't have permission to modify it"
                    }

                # Prepare update data based on what was provided
                # Use existing values if not provided
                title = description if description is not None else existing_todo.title
                desc = description if description is not None else existing_todo.description
                completed_val = completed if completed is not None else existing_todo.completed

                # Create TodoBase object with updated data
                update_data = TodoBase(
                    title=title,
                    description=desc,
                    completed=completed_val,
                    user_id=user_id
                )

                # Update the todo using the existing service
                updated_todo = self.todo_service_class.update_todo(session, task_id, user_id, update_data)

                status = "completed" if completed else "updated"
                return {
                    "success": True,
                    "task": updated_todo.dict() if hasattr(updated_todo, 'dict') else updated_todo.__dict__,
                    "message": f"Successfully {status} task '{updated_todo.title}'"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to update task: {str(e)}"
            }

    def complete_task(self, task_id: str, user_id: str) -> Dict[str, Any]:
        """
        Mark a task as completed via the existing Todo service
        """
        try:
            with next(get_session()) as session:
                # Use the toggle method to mark as completed
                updated_todo = self.todo_service_class.toggle_todo_completion(session, task_id, user_id)

                return {
                    "success": True,
                    "task": updated_todo.dict() if hasattr(updated_todo, 'dict') else updated_todo.__dict__,
                    "message": f"Successfully marked '{updated_todo.title}' as completed"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to complete task: {str(e)}"
            }

    def delete_task(self, task_id: str, user_id: str) -> Dict[str, Any]:
        """
        Delete a task via the existing Todo service
        """
        try:
            with next(get_session()) as session:
                # First, verify the user owns this task by attempting to get it
                try:
                    self.todo_service_class.get_todo(session, task_id, user_id)
                except Exception:
                    return {
                        "success": False,
                        "message": "Task not found or you don't have permission to delete it"
                    }

                # Delete the todo using the existing service
                self.todo_service_class.delete_todo(session, task_id, user_id)

                return {
                    "success": True,
                    "message": "Task successfully deleted"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to delete task: {str(e)}"
            }

    def get_tool(self, tool_name: str) -> Callable:
        """Get a specific tool by name"""
        return self.tools.get(tool_name)

    def list_available_tools(self) -> list:
        """List all available tools"""
        return list(self.tools.keys())