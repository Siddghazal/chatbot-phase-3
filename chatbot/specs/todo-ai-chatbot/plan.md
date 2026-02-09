# Implementation Plan: Todo AI Chatbot

**Branch**: `002-todo-ai-chatbot` | **Date**: 2026-02-04 | **Spec**: [link]
**Input**: Feature specification from `/specs/todo-ai-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of Phase III Todo AI Chatbot that allows users to manage existing Todos via natural language. The system adds an AI-powered chat interface on top of the existing Phase II Todo backend without modifying any existing functionality. The architecture uses MCP tools to connect the AI agent to existing Todo services, ensuring a stateless design where all state is stored in the database.

## Technical Context

**Language/Version**: Python 3.11, FastAPI
**Primary Dependencies**: OpenAI Agents SDK, MCP SDK, SQLModel, Better Auth
**Storage**: Neon PostgreSQL (existing from Phase II)
**Testing**: pytest (existing from Phase II)
**Target Platform**: Linux server
**Project Type**: Web application extension
**Performance Goals**: <2 second response time for chat interactions
**Constraints**: <500ms p95 latency for MCP tool calls, stateless backend, no direct DB access for AI agent
**Scale/Scope**: 10k concurrent users, 1M chat messages

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase Compliance Verification
- [x] Confirm project phase (I, II, or III) based on feature requirements - Phase III
- [x] Verify technology stack aligns with approved Phase matrix - AI/MCP compliant
- [x] Ensure architecture decisions comply with Phase constraints - Stateless design
- [x] Validate that no unauthorized technologies from future phases are included - All Phase III approved
- [x] Confirm development approach follows Phase-based progression rules - Building on Phase II
- [x] For Phase III: Verify AI/MCP compliance (OpenAI Agents SDK, MCP Server, stateless design)
- [x] For Phase III: Confirm no modifications to existing Phase II Todo functionality

### Technology Gate Requirements
- [x] Backend technology matches approved Phase (console app for Phase I, Python REST API for Phase II, etc.)
- [x] Database selection complies with Phase (in-memory only for Phase I, Neon PostgreSQL for Phase II, etc.)
- [x] Frontend technology aligns with Phase (console for Phase I, Next.js for Phase II, etc.)
- [x] Authentication approach matches Phase requirements (none for Phase I, Better Auth for Phase II, etc.)
- [x] Third-party services and frameworks are approved for current Phase
- [x] For Phase III: Verify AI/MCP compliance (OpenAI Agents SDK, MCP Server, stateless design)
- [x] For Phase III: Confirm no modifications to existing Phase II Todo functionality

## Project Structure

### Documentation (this feature)

```text
specs/todo-ai-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── todo.py          # Existing from Phase II (unchanged)
│   │   ├── conversation.py  # New: Conversation model
│   │   └── message.py       # New: Message model
│   ├── services/
│   │   ├── __init__.py
│   │   ├── todo_service.py  # Existing from Phase II (unchanged)
│   │   └── chat_service.py  # New: Chat service logic
│   ├── api/
│   │   ├── __init__.py
│   │   ├── todo_router.py   # Existing from Phase II (unchanged)
│   │   └── chat_router.py   # New: Chat API endpoints
│   ├── mcp/
│   │   ├── __init__.py
│   │   ├── server.py        # New: MCP server implementation
│   │   └── tools.py         # New: MCP tools definitions
│   └── agents/
│       ├── __init__.py
│       ├── config.py        # New: Agent configuration
│       └── runner.py        # New: Agent execution logic
└── tests/
    ├── unit/
    ├── integration/
    └── contract/
```

**Structure Decision**: Extending existing backend structure to add chat functionality while preserving all Phase II components

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Extension of existing backend | Need to add chat functionality without creating new service | Would require complex inter-service communication |

---

## Stage 1: Database Preparation

**Goal**: Add Conversation and Message models to the existing database schema while ensuring compatibility with existing Todo tables.

**Files/Modules to be created or extended**:
- `backend/src/models/conversation.py` - Conversation model definition
- `backend/src/models/message.py` - Message model definition
- `backend/migrations/` - Migration files for new tables
- `backend/src/database.py` - Database connection/config (may need updates for new models)

**Clear boundaries (what must NOT be touched)**:
- `backend/src/models/todo.py` - Existing Todo model from Phase II
- Existing Todo table schema and relationships
- Phase II database migration files
- Authentication-related database tables

**Verification criteria**:
- New Conversation and Message models can be created in database
- Existing Todo model remains unchanged and functional
- Database migrations run successfully without affecting existing data
- Foreign key relationships work correctly between new and existing tables
- No breaking changes to existing database operations

---

## Stage 2: MCP Server Setup

**Goal**: Initialize MCP server using Official MCP SDK and define stateless MCP tools that map to existing Todo service functions with user ownership validation.

**Files/Modules to be created or extended**:
- `backend/src/mcp/server.py` - MCP server implementation
- `backend/src/mcp/tools.py` - MCP tools definitions (add_task, list_tasks, update_task, complete_task, delete_task)
- `backend/src/mcp/__init__.py` - MCP module initialization
- `backend/src/mcp/config.py` - MCP server configuration

**Clear boundaries (what must NOT be touched)**:
- Existing Todo service implementations in `todo_service.py`
- Phase II authentication mechanisms
- Direct database access patterns in existing services
- Phase II API routes and controllers

**Verification criteria**:
- MCP server starts successfully and registers all required tools
- Each MCP tool correctly maps to existing Todo service functions
- User ownership validation works for all MCP tool calls
- Tools are stateless and don't maintain session data
- MCP tools return structured responses as specified

---

## Stage 3: AI Agent Configuration

**Goal**: Configure OpenAI Agents SDK with proper instructions and behavior rules, registering MCP tools while ensuring the agent has no direct database access.

**Files/Modules to be created or extended**:
- `backend/src/agents/config.py` - Agent configuration and instructions
- `backend/src/agents/runner.py` - Agent execution logic
- `backend/src/agents/__init__.py` - Agent module initialization
- `backend/src/agents/prompts.py` - Agent prompt templates

**Clear boundaries (what must NOT be touched)**:
- Existing database access patterns in Phase II
- Direct Todo model manipulation outside of services
- Phase II authentication system
- Existing Todo service internal implementations

**Verification criteria**:
- OpenAI Agent initializes with registered MCP tools
- Agent follows specified behavior rules and constraints
- Agent cannot access database directly (only through MCP tools)
- Agent correctly interprets natural language and selects appropriate tools
- Agent generates appropriate responses based on tool execution results

---

## Stage 4: Chat API Endpoint

**Goal**: Implement stateless chat endpoint that loads and persists conversation history, integrates agent execution, and returns structured responses.

**Files/Modules to be created or extended**:
- `backend/src/api/chat_router.py` - Chat API endpoints
- `backend/src/services/chat_service.py` - Chat business logic
- `backend/src/api/__init__.py` - API module updates to include chat router

**Clear boundaries (what must NOT be touched)**:
- Existing Todo API endpoints in `todo_router.py`
- Phase II authentication middleware
- Existing Todo service implementations
- Direct database access patterns outside of services

**Verification criteria**:
- Chat endpoint accepts user messages and conversation context
- Conversation history is properly loaded and maintained
- AI agent executes with correct context and tools
- Responses are properly formatted and persisted
- Endpoint is stateless (no server-side session storage)

---

## Stage 5: Frontend (ChatKit UI)

**Goal**: Set up minimal ChatKit interface that connects to the chat endpoint, displays messages only, with no task list UI or business logic in frontend.

**Files/Modules to be created or extended**:
- `frontend/pages/chat.jsx` - Chat interface page
- `frontend/components/ChatInterface.jsx` - Reusable chat component
- `frontend/lib/chat-api.js` - API client for chat endpoint
- `frontend/styles/chat.css` - Chat-specific styling

**Clear boundaries (what must NOT be touched)**:
- Existing Todo list UI components from Phase II
- Todo management forms/buttons from Phase II
- Phase II routing for Todo functionality
- Any business logic for Todo operations in frontend

**Verification criteria**:
- Chat interface connects successfully to backend endpoint
- Messages display properly with appropriate user/assistant indicators
- Natural language input works correctly
- No Todo-specific UI elements (lists, checkboxes, etc.) are present
- Frontend contains no business logic for Todo operations

---

## Stage 6: Authentication & Authorization

**Goal**: Reuse existing auth system to ensure chat requests are user-scoped and conversation ownership is validated.

**Files/Modules to be created or extended**:
- `backend/src/api/chat_router.py` - Add auth middleware to chat endpoints
- `backend/src/services/chat_service.py` - Add user ownership validation
- `backend/src/mcp/tools.py` - Ensure tools validate user ownership
- `backend/src/middleware/auth.py` - Potentially extend auth middleware if needed

**Clear boundaries (what must NOT be touched)**:
- Existing Better Auth configuration
- Phase II authentication service implementations
- User model and authentication database tables
- Existing auth middleware functionality

**Verification criteria**:
- Chat endpoints require valid authentication
- Users can only access their own conversations
- MCP tools validate that users own the todos they're modifying
- No unauthorized access to other users' data
- Authentication system remains unchanged from Phase II

---

## Stage 7: Error Handling & Validation

**Goal**: Implement comprehensive error handling for missing tasks, invalid commands, AI failures, and safe fallbacks.

**Files/Modules to be created or extended**:
- `backend/src/agents/runner.py` - Add error handling for agent execution
- `backend/src/mcp/tools.py` - Add validation and error handling for tools
- `backend/src/api/chat_router.py` - Add API-level error handling
- `backend/src/services/chat_service.py` - Add service-level error handling
- `backend/src/exceptions.py` - Custom exception definitions

**Clear boundaries (what must NOT be touched)**:
- Existing error handling in Phase II Todo services
- Phase II authentication error handling
- Existing database transaction patterns
- Core FastAPI error handling middleware

**Verification criteria**:
- Invalid Todo IDs in MCP tools return appropriate errors
- Missing tasks are handled gracefully with informative responses
- AI failures result in safe fallback responses
- Invalid natural language commands are handled appropriately
- Error responses maintain conversation context and don't crash the system

---

## Stage 8: Environment & Configuration

**Goal**: Define required environment variables ensuring compatibility with Phase II setup without duplicates or conflicts.

**Files/Modules to be created or extended**:
- `backend/.env.example` - Updated example environment file
- `backend/src/config.py` - Configuration management
- `backend/src/mcp/config.py` - MCP-specific configuration
- `backend/src/agents/config.py` - Agent-specific configuration

**Clear boundaries (what must NOT be touched)**:
- Phase II environment variable requirements
- Existing Better Auth configuration variables
- Phase II database connection variables
- Production deployment configurations

**Verification criteria**:
- All required Phase III variables are documented
- No conflicts with existing Phase II variables
- Proper separation between Phase II and Phase III configuration
- Configuration loads correctly in all environments
- Sensitive variables are properly secured

---

## Stage 9: Testing & Verification

**Goal**: Conduct comprehensive testing including manual chat scenarios, stateless behavior verification, restart-resilience, and CRUD coverage via chat.

**Files/Modules to be created or extended**:
- `backend/tests/integration/test_chat_api.py` - Chat API integration tests
- `backend/tests/unit/test_mcp_tools.py` - MCP tools unit tests
- `backend/tests/unit/test_agents.py` - Agent behavior tests
- `backend/tests/integration/test_conversation_flow.py` - End-to-end conversation tests

**Clear boundaries (what must NOT be touched)**:
- Existing Phase II Todo functionality tests
- Phase II authentication tests
- Phase II database model tests
- Existing test suite structure and runners

**Verification criteria**:
- Manual chat test scenarios work as expected
- Stateless behavior verified (server restart doesn't lose state)
- Restart-resilience confirmed (conversations persist across restarts)
- All Todo CRUD operations work via chat interface
- Error scenarios are handled properly in tests

---

## Stage 10: Deployment Readiness

**Goal**: Ensure backend deploys as a single service with shared infrastructure, and frontend deploy compatibility.

**Files/Modules to be created or extended**:
- `backend/Dockerfile` - Updated Docker configuration (if needed)
- `backend/deploy/` - Deployment configurations
- `frontend/vercel.json` - Vercel deployment configuration for frontend
- `README.md` - Updated deployment instructions

**Clear boundaries (what must NOT be touched)**:
- Phase II deployment infrastructure
- Existing production URLs and configurations
- Phase II service discovery mechanisms
- Existing monitoring and logging setups

**Verification criteria**:
- Backend deploys as single service incorporating both Todo and Chat functionality
- Chatbot and Todo features share the same backend service
- Frontend deploys successfully with appropriate domain allowlist settings
- Health checks pass for the combined service
- Monitoring and logging include both Todo and Chat operations