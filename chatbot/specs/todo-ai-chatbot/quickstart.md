# Todo AI Chatbot Quick Start Guide

## Overview
This guide explains how to set up and run the Todo AI Chatbot that allows users to manage their Todo items through natural language commands.

## Prerequisites
- Python 3.11+
- Node.js 16+ (for frontend)
- PostgreSQL database (if using the SQLModel implementation)

## Backend Setup

1. **Install dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your configuration:
   - Set your database URL
   - Set your OpenAI API key
   - Update the secret key

3. **Initialize the database** (if using SQLModel):
   ```bash
   python init_db.py
   ```

4. **Run the backend**:
   ```bash
   python -m uvicorn src.api.main:app --reload --port 8000
   ```

## Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   ```

## Usage

1. **Sign up or sign in** to your account using the existing authentication endpoints
2. **Access the chat interface** at `http://localhost:3000/chat`
3. **Use natural language commands** to manage your todos:
   - "Add a new task to buy groceries"
   - "Show me my todos"
   - "Mark grocery shopping as complete"
   - "Delete the meeting task"
   - "Update the project deadline to tomorrow"

## API Endpoints

- `POST /api/chat` - Main chat endpoint (requires authentication)
- `GET /api/v1/health` - Health check
- Existing Todo API endpoints remain unchanged from Phase II

## Architecture

The system consists of:
- **Frontend**: React/Next.js chat interface
- **Backend**: FastAPI with chat endpoint
- **AI Agent**: OpenAI GPT with MCP tools
- **MCP Server**: Exposes Todo operations as tools for the AI
- **Database**: PostgreSQL storing conversations and messages

## MCP Tools Available

- `add_task`: Add a new task to the user's todo list
- `list_tasks`: List all tasks for the user
- `update_task`: Update an existing task
- `complete_task`: Mark a task as completed
- `delete_task`: Delete a task from the user's list

## Error Handling

The system handles various error scenarios:
- Invalid API keys
- Database connection issues
- Unauthorized access attempts
- Malformed user requests
- AI service failures

## Testing

To manually test the functionality:
1. Create a new account
2. Add a few test todos using the chat interface
3. Try listing, updating, completing, and deleting todos
4. Verify conversation persistence across sessions