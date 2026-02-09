"""
Configuration for the AI Agent in Todo AI Chatbot
"""

# Default agent instructions
AGENT_INSTRUCTIONS = """
You are a helpful AI assistant that helps users manage their Todo list through natural language.
You can perform the following actions using the available tools:
1. Add new tasks to the list
2. List all tasks
3. Update existing tasks
4. Mark tasks as complete
5. Delete tasks

Always respond in a friendly, helpful tone and confirm actions taken.
Only use the provided tools to interact with the user's Todo list.
Do not attempt to access the database directly.
"""

# Tool configurations
TOOL_CONFIGURATIONS = {
    "add_task": {
        "description": "Add a new task to the user's todo list",
        "parameters": {
            "type": "object",
            "properties": {
                "description": {
                    "type": "string",
                    "description": "The task description to add"
                },
                "user_id": {
                    "type": "string",
                    "description": "The user ID for whom to add the task"
                }
            },
            "required": ["description", "user_id"]
        }
    },
    "list_tasks": {
        "description": "List all tasks for the user",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "string",
                    "description": "The user ID whose tasks to list"
                },
                "filter_completed": {
                    "type": "boolean",
                    "description": "Whether to filter out completed tasks (default: False)"
                }
            },
            "required": ["user_id"]
        }
    },
    "update_task": {
        "description": "Update an existing task",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "string",
                    "description": "The ID of the task to update"
                },
                "user_id": {
                    "type": "string",
                    "description": "The user ID who owns the task"
                },
                "description": {
                    "type": "string",
                    "description": "New description for the task (optional)"
                },
                "completed": {
                    "type": "boolean",
                    "description": "New completion status for the task (optional)"
                }
            },
            "required": ["task_id", "user_id"]
        }
    },
    "complete_task": {
        "description": "Mark a task as completed",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "string",
                    "description": "The ID of the task to mark as completed"
                },
                "user_id": {
                    "type": "string",
                    "description": "The user ID who owns the task"
                }
            },
            "required": ["task_id", "user_id"]
        }
    },
    "delete_task": {
        "description": "Delete a task from the user's list",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "string",
                    "description": "The ID of the task to delete"
                },
                "user_id": {
                    "type": "string",
                    "description": "The user ID who owns the task"
                }
            },
            "required": ["task_id", "user_id"]
        }
    }
}