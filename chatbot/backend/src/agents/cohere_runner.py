"""
Cohere Agent Runner for Todo AI Chatbot
Handles the execution of the AI agent with MCP tools using Cohere API
"""
import asyncio
import json
import cohere
from typing import Dict, Any, List
from .config import AGENT_INSTRUCTIONS
from ..mcp.tools import MCPTodoTools
from ..services.todo_service import TodoService


class CohereAgentRunner:
    """
    Runs the AI agent with access to MCP tools for Todo management using Cohere API
    """

    def __init__(self, api_key: str, mcp_tools: MCPTodoTools):
        self.client = cohere.Client(api_key) if api_key else None
        self.mcp_tools = mcp_tools

    async def run_agent(self, user_message: str, user_id: str, conversation_history: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Run the AI agent with the user's message and return a response
        """
        try:
            # Prepare the messages for the AI model
            # Convert conversation history to a single context string for Cohere
            context_parts = []
            
            # Add system instructions
            context_parts.append(f"System: {AGENT_INSTRUCTIONS}")
            
            # Add conversation history
            for msg in conversation_history:
                role = msg.get('role', 'user')
                content = msg.get('content', '')
                context_parts.append(f"{role.capitalize()}: {content}")
            
            # Add the current user message
            context_parts.append(f"User: {user_message}")
            
            context = "\n\n".join(context_parts)
            
            # Check if client is available
            if self.client is None:
                # Return a default response when API key is not configured
                response_text = "I'm currently unable to process your request. Please make sure the API key is configured."
            else:
                # Call the Cohere API
                response = self.client.chat(
                    message=user_message,
                    model="command-r",
                    temperature=0.3,
                    preamble=AGENT_INSTRUCTIONS
                )

                response_text = response.text
            
            # Check if the response contains tool/function calls
            # Since Cohere doesn't have native function calling like OpenAI,
            # we'll need to parse the response for potential tool calls
            tool_calls_executed = []
            
            # Look for patterns that suggest tool usage
            # This is a simplified approach - in a production system, you'd want more robust parsing
            if any(tool_name in response_text.lower() for tool_name in ['add_task', 'list_tasks', 'update_task', 'complete_task', 'delete_task']):
                # Attempt to extract tool calls from the response
                tool_calls_executed = await self._process_tool_calls(response_text, user_id)
                
            return {
                "response": response_text,
                "tool_calls": tool_calls_executed,
                "success": True
            }

        except Exception as e:
            return {
                "response": f"I'm sorry, I encountered an error: {str(e)}. Please try rephrasing your request.",
                "tool_calls": [],
                "success": False
            }
    
    async def _process_tool_calls(self, response_text: str, user_id: str) -> List[str]:
        """
        Process potential tool calls from the Cohere response
        This is a simplified implementation - in a real system you'd want more sophisticated parsing
        """
        tool_calls_executed = []
        
        # Simple keyword-based detection and execution of tools
        # In a real implementation, you'd want to use more sophisticated NLP to extract arguments
        
        # Example: Look for patterns indicating tool usage
        if 'add_task' in response_text.lower() or 'add a task' in response_text.lower() or 'create a task' in response_text.lower():
            # Extract task description (simplified approach)
            # This is a basic implementation - real parsing would be more sophisticated
            import re
            # Look for phrases like "add task: <description>" or similar
            matches = re.findall(r'(?:add|create)\s+(?:a\s+)?(?:task|todo)[:\s]+([^.!?]+)', response_text, re.IGNORECASE)
            if matches:
                description = matches[0].strip()
                try:
                    await asyncio.to_thread(
                        self.mcp_tools.add_task,
                        description=description,
                        user_id=user_id
                    )
                    tool_calls_executed.append("add_task")
                except Exception:
                    pass  # Silently handle errors in this simplified implementation
        
        elif 'list_tasks' in response_text.lower() or 'list my tasks' in response_text.lower() or 'show tasks' in response_text.lower():
            try:
                await asyncio.to_thread(
                    self.mcp_tools.list_tasks,
                    user_id=user_id,
                    filter_completed=False
                )
                tool_calls_executed.append("list_tasks")
            except Exception:
                pass  # Silently handle errors in this simplified implementation
                
        elif 'complete_task' in response_text.lower() or 'mark as complete' in response_text.lower() or 'finish task' in response_text.lower():
            # Extract task ID if mentioned (simplified approach)
            import re
            matches = re.findall(r'task.*?(\d+)', response_text, re.IGNORECASE)
            if matches:
                task_id = matches[0]
                try:
                    await asyncio.to_thread(
                        self.mcp_tools.complete_task,
                        task_id=task_id,
                        user_id=user_id
                    )
                    tool_calls_executed.append("complete_task")
                except Exception:
                    pass  # Silently handle errors in this simplified implementation
                    
        elif 'delete_task' in response_text.lower() or 'remove task' in response_text.lower():
            # Extract task ID if mentioned (simplified approach)
            import re
            matches = re.findall(r'task.*?(\d+)', response_text, re.IGNORECASE)
            if matches:
                task_id = matches[0]
                try:
                    await asyncio.to_thread(
                        self.mcp_tools.delete_task,
                        task_id=task_id,
                        user_id=user_id
                    )
                    tool_calls_executed.append("delete_task")
                except Exception:
                    pass  # Silently handle errors in this simplified implementation
        
        elif 'update_task' in response_text.lower() or 'edit task' in response_text.lower():
            # Extract task ID and description if mentioned (simplified approach)
            import re
            id_matches = re.findall(r'task.*?(\d+)', response_text, re.IGNORECASE)
            desc_matches = re.findall(r'update.*?to[:\s]+([^.!?]+)', response_text, re.IGNORECASE)
            
            if id_matches and desc_matches:
                task_id = id_matches[0]
                description = desc_matches[0].strip()
                try:
                    await asyncio.to_thread(
                        self.mcp_tools.update_task,
                        task_id=task_id,
                        user_id=user_id,
                        description=description,
                        completed=None  # Don't change completion status
                    )
                    tool_calls_executed.append("update_task")
                except Exception:
                    pass  # Silently handle errors in this simplified implementation
        
        return tool_calls_executed