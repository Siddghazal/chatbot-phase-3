# Feature Specification: Todo AI Chatbot

**Feature Branch**: `002-todo-ai-chatbot`
**Created**: 2026-02-04
**Status**: Draft
**Input**: User description: "Phase III: Todo AI Chatbot - Build an AI-powered chatbot that allows users to manage existing Todos via natural language, using MCP (Model Context Protocol) and OpenAI Agents SDK, without changing the Phase II Todo implementation."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Natural Language Todo Management (Priority: P1)

Users can manage their Todo items using natural language commands through a chat interface.

**Why this priority**: This is the core functionality that delivers value - allowing users to interact with their Todo list naturally without needing to learn specific commands or UI controls.

**Independent Test**: Can be fully tested by sending natural language messages to the chat endpoint and verifying the AI correctly interprets intent and manages Todo items via MCP tools.

**Acceptance Scenarios**:

1. **Given** user has existing todos, **When** user says "Add a new todo to buy groceries", **Then** a new todo "buy groceries" is created and returned in the AI response
2. **Given** user has multiple todos, **When** user says "Show me my todos", **Then** the AI responds with a list of current todos
3. **Given** user has an incomplete todo, **When** user says "Mark grocery shopping as complete", **Then** the todo is marked complete and confirmed in the AI response

---

### User Story 2 - Conversational Todo Updates (Priority: P2)

Users can update existing Todo items through conversational interactions.

**Why this priority**: Enables users to modify existing todos naturally without needing to remember specific edit commands.

**Independent Test**: Can be tested by creating a todo, then updating it through natural language commands and verifying the changes.

**Acceptance Scenarios**:

1. **Given** user has a todo "buy milk", **When** user says "Change my milk todo to buy almond milk", **Then** the todo is updated to "buy almond milk" and confirmed in the AI response
2. **Given** user has an incomplete todo, **When** user says "Complete the meeting prep task", **Then** the task is marked complete and confirmed

---

### User Story 3 - Todo Deletion via Chat (Priority: P3)

Users can delete Todo items through natural language commands.

**Why this priority**: Completes the full CRUD cycle for Todo management through the chat interface.

**Independent Test**: Can be tested by creating a todo, then deleting it through natural language and verifying it's removed.

**Acceptance Scenarios**:

1. **Given** user has a todo "clean house", **When** user says "Delete the clean house todo", **Then** the todo is deleted and confirmed in the AI response

---

### Edge Cases

- What happens when user requests to modify a todo that doesn't exist?
- How does system handle invalid natural language that doesn't map to any Todo action?
- What happens when user tries to modify a todo they don't own?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a chat endpoint that accepts natural language input and returns AI-generated responses
- **FR-002**: System MUST map natural language to Todo CRUD operations via MCP tools
- **FR-003**: System MUST maintain conversation context across multiple chat messages
- **FR-004**: System MUST persist all chat conversations and messages to the database
- **FR-005**: System MUST validate user ownership of Todo items before allowing modifications
- **FR-006**: System MUST use existing Phase II Todo services for all database operations (no direct DB access)
- **FR-007**: System MUST provide a basic chat UI using OpenAI ChatKit
- **FR-008**: System MUST handle errors gracefully and provide informative responses to users

### Phase Compliance Requirements

- **PCR-001**: Solution MUST comply with technology stack for current development phase (Phase III)
- **PCR-002**: Architecture decisions MUST align with approved Phase III technology matrix
- **PCR-003**: Selected frameworks MUST be authorized for current development phase (OpenAI Agents SDK, MCP Server)
- **PCR-004**: Authentication approach MUST use existing Phase II implementation (Better Auth)
- **PCR-005**: Database technology MUST use existing Neon PostgreSQL from Phase II
- **PCR-006**: Solution MUST NOT modify existing Phase II Todo backend functionality (routes, models, services)
- **PCR-007**: AI agents MUST interact with Todos only via MCP tools (no direct database access)
- **PCR-008**: MCP tools MUST be stateless and validate user ownership of Todo items

### Key Entities *(include if feature involves data)*

- **Conversation**: Represents a chat session between user and AI, contains metadata and message history
- **Message**: Represents individual chat messages (user input or AI responses) within a conversation
- **Todo**: Existing entity from Phase II, managed via MCP tools (no direct access allowed)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully add, list, update, complete, and delete Todo items through natural language commands
- **SC-002**: AI correctly interprets at least 90% of common Todo management commands
- **SC-003**: Chat response time stays under 3 seconds for typical interactions
- **SC-004**: All conversation history is preserved and accessible across sessions
- **SC-005**: System maintains security by validating user ownership of Todo items before modifications

---

## Technical Specification

### 1. System Components

#### ChatKit Frontend
- **Responsibility**: Provides minimal chat interface for sending/receiving messages
- **Boundaries**: Only handles UI presentation and message transmission; no business logic
- **Scope**: Basic chat input/output, message history display, connection management
- **Constraints**: Must NOT contain visual Todo UI (lists, buttons, checkboxes)

#### FastAPI Backend
- **Responsibility**: Handles HTTP requests, manages authentication, coordinates chat flow
- **Boundaries**: Acts as orchestrator between frontend, AI agent, MCP tools, and database
- **Scope**: Chat endpoint, conversation management, authentication middleware
- **Constraints**: Must NOT modify existing Todo routes/models/services from Phase II

#### Chat API Endpoint
- **Responsibility**: Processes user chat requests, manages conversation state, returns AI responses
- **Boundaries**: Stateless request handler that loads context and persists responses
- **Scope**: Request validation, conversation history retrieval, agent execution, response formatting

#### OpenAI Agents SDK (Agent + Runner)
- **Responsibility**: Interprets natural language, selects appropriate MCP tools, generates responses
- **Boundaries**: Cannot access database directly; must use MCP tools only
- **Scope**: Intent detection, tool selection, response generation
- **Constraints**: Must validate user ownership through MCP tools

#### MCP Server
- **Responsibility**: Exposes Todo functionality as tools for the AI agent
- **Boundaries**: Maps tool calls to existing Phase II services
- **Scope**: Tool definitions, parameter validation, service delegation
- **Constraints**: Must validate user ownership and be stateless

#### Database (Neon PostgreSQL)
- **Responsibility**: Persists conversation history, messages, and user data
- **Boundaries**: Read/write operations limited to new conversation/message tables
- **Scope**: Store chat conversations, messages; access existing Todo data through services
- **Constraints**: No direct modification of Todo data allowed; must use services

### 2. Chat API Specification

#### Endpoint: `POST /api/chat`

**Request Payload Structure:**
```json
{
  "message": "string (required) - User's natural language message",
  "conversation_id": "string (optional) - Existing conversation ID, if null creates new",
  "user_id": "string (required) - Authenticated user ID"
}
```

**Response Payload Structure:**
```json
{
  "conversation_id": "string - Current conversation ID",
  "message_id": "string - ID of the AI response message",
  "response": "string - AI-generated response to user message",
  "timestamp": "ISO string - When response was generated"
}
```

**How conversation_id is handled:**
- If `conversation_id` is provided and exists in DB, load existing conversation
- If `conversation_id` is null or doesn't exist, create new conversation
- All messages are associated with the conversation for context

**Stateless request lifecycle:**
1. Authenticate user from request context
2. Validate request payload
3. Load conversation history from DB (if exists)
4. Append user message to conversation history
5. Run AI agent with MCP tools using conversation history as context
6. Store AI response in DB
7. Return response to frontend

### 3. Conversation Flow (Step-by-Step)

**Runtime Flow:**

1. **Receive user message**: Extract message content and conversation context from HTTP request
2. **Load conversation history**: Query database for existing conversation and messages using conversation_id
3. **Append new user message**: Save user's message to database with timestamp and user context
4. **Run agent with MCP tools**: Initialize OpenAI agent with conversation history and available MCP tools
5. **Agent processes request**: AI interprets intent and selects appropriate MCP tool(s)
6. **MCP tools execute**: Tools call existing Phase II Todo services with proper authentication
7. **Agent generates response**: AI creates natural language response based on tool execution results
8. **Persist assistant message**: Save AI's response to database with timestamp and assistant role
9. **Return response to frontend**: Send formatted response back to ChatKit frontend

### 4. MCP Server & Tools

#### add_task
- **Purpose**: Create a new Todo item based on user's natural language request
- **Input Parameters**: `{ "description": "string (required) - Todo description" }`
- **Output Schema**: `{ "success": "boolean", "task": "Todo object", "message": "string - Confirmation message" }`
- **Maps to**: Existing `create_todo()` service from Phase II

#### list_tasks
- **Purpose**: Retrieve all Todo items for the authenticated user
- **Input Parameters**: `{ "filter_completed": "boolean (optional) - Whether to exclude completed tasks" }`
- **Output Schema**: `{ "success": "boolean", "tasks": "array of Todo objects", "count": "number" }`
- **Maps to**: Existing `get_todos()` service from Phase II

#### update_task
- **Purpose**: Modify an existing Todo item based on user's request
- **Input Parameters**: `{ "task_id": "string (required) - ID of task to update", "description": "string (optional) - New description", "completed": "boolean (optional) - New completion status" }`
- **Output Schema**: `{ "success": "boolean", "task": "Updated Todo object", "message": "string - Confirmation message" }`
- **Maps to**: Existing `update_todo()` service from Phase II

#### complete_task
- **Purpose**: Mark a Todo item as completed
- **Input Parameters**: `{ "task_id": "string (required) - ID of task to complete" }`
- **Output Schema**: `{ "success": "boolean", "task": "Updated Todo object", "message": "string - Confirmation message" }`
- **Maps to**: Existing `update_todo()` service from Phase II (with completed=true)

#### delete_task
- **Purpose**: Remove a Todo item from the user's list
- **Input Parameters**: `{ "task_id": "string (required) - ID of task to delete" }`
- **Output Schema**: `{ "success": "boolean", "message": "string - Confirmation message" }`
- **Maps to**: Existing `delete_todo()` service from Phase II

### 5. AI Agent Behavior

#### Intent Detection Rules:
- Parse natural language for keywords indicating Todo actions (add, create, list, show, update, complete, delete, remove)
- Match against existing Todo items when referenced by name or partial description
- Identify user intent to create, read, update, or delete Todo items

#### Tool Selection Logic:
- If intent is to create/add: use `add_task` tool
- If intent is to list/show/view: use `list_tasks` tool
- If intent is to update/change/modify: use `update_task` tool
- If intent is to complete/done/mark: use `complete_task` tool
- If intent is to delete/remove: use `delete_task` tool
- For unrecognized intents: return helpful response and ask for clarification

#### Confirmation Response Format:
- Confirm successful operations with natural language ("I've added 'buy groceries' to your list")
- Provide context when listing items ("You have 3 items on your list: ...")
- Acknowledge deletions/completions ("I've marked 'grocery shopping' as complete")

#### Error Handling Behavior:
- Handle invalid requests with helpful suggestions
- Report when requested Todo items don't exist
- Communicate permission errors if user doesn't own requested item
- Gracefully handle tool execution failures

#### Constraints:
- Agent cannot access database directly - must use MCP tools only
- Agent must validate user ownership through MCP tools
- Agent must respect existing authentication and authorization

### 6. Data Models

#### Conversation
```sql
CREATE TABLE conversations (
  id VARCHAR(36) PRIMARY KEY,
  user_id VARCHAR(36) NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

#### Message
```sql
CREATE TABLE messages (
  id VARCHAR(36) PRIMARY KEY,
  conversation_id VARCHAR(36) NOT NULL,
  user_id VARCHAR(36) NOT NULL,
  role VARCHAR(20) NOT NULL, -- 'user' or 'assistant'
  content TEXT NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

#### Todo (Existing from Phase II - NO CHANGES)
- **Note**: Existing Todo model from Phase II remains unchanged
- **Schema**: Preserved from Phase II implementation
- **Constraints**: No modifications allowed to existing Todo model

### 7. Frontend (ChatKit)

#### Minimal Chat UI Only:
- Basic message input field
- Message history display area
- Send button
- Loading indicators for AI responses

#### Message Input + Response Display:
- Accept natural language input from user
- Display user messages with timestamp/user indicator
- Display AI responses with timestamp/assistant indicator
- Auto-scroll to latest message

#### No Visual Todo UI:
- No todo lists, checkboxes, or task management UI elements
- No buttons for add/edit/delete operations outside of chat
- No visual representation of Todo state

#### No Business Logic in Frontend:
- Frontend only handles presentation of chat interface
- All Todo management logic handled by backend AI agent
- Frontend communicates only via chat API endpoint

### 8. Environment Variables

#### Reused from Phase II:
- `DATABASE_URL` - Neon PostgreSQL connection string
- `AUTH_SECRET` - Better Auth secret for authentication
- `AUTH_URL` - Authentication base URL

#### New for Phase III:
- `OPENAI_API_KEY` - API key for OpenAI services
- `MCP_SERVER_PORT` - Port for MCP server (default: 8001)
- `CHAT_KIT_API_KEY` - API key for ChatKit integration (if needed)

### 9. Non-Goals (Important)

#### Explicitly Out of Scope:
- **Visual Todo UI**: No traditional todo list interfaces, checkboxes, or task management UI
- **Refactoring Phase II**: No changes to existing Todo routes, models, or services
- **Database Schema Changes**: No modifications to existing Todo table structure
- **Authentication Changes**: No modifications to existing Better Auth implementation
- **Custom AI Training**: No custom model training - use OpenAI's existing capabilities
- **Advanced NLP Processing**: No custom natural language processing - rely on OpenAI agents
- **Real-time Collaboration**: No multi-user collaboration on Todo lists
- **File Attachments**: No file upload capabilities to chat
- **Push Notifications**: No notification system beyond chat interface
- **Offline Capabilities**: No offline chat functionality

#### System Boundaries:
- AI agent must not access database directly
- MCP tools must validate user ownership
- Existing Phase II functionality must remain 100% intact
- All state changes must go through existing Todo services via MCP tools