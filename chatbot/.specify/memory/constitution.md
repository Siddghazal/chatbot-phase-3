<!--
Sync Impact Report:
Version change: 1.1.0 → 1.2.0
Modified principles: Phase III section updated with AI Chatbot requirements
Added sections: Phase III Todo AI Chatbot architecture, MCP tools, data models
Removed sections: None
Templates requiring updates: ✅ Updated / ⚠ Pending
- .specify/templates/plan-template.md: Updated Constitution Check section to include AI/MCP compliance
- .specify/templates/spec-template.md: Updated to reflect AI chatbot requirements
- .specify/templates/tasks-template.md: Updated to reflect AI/MCP task organization
Follow-up TODOs: None
-->

# TodoApp Constitution

## Core Principles

### I. Phase-Based Development
Development follows a structured progression through distinct phases with specific technology constraints. Projects MUST adhere to the technology limitations and requirements of their current phase. Each phase builds upon the previous one, maintaining backward compatibility while introducing new capabilities.

### II. Technology Stack Adherence
All implementations MUST comply with the approved technology matrix for the current development phase. Unauthorized technologies MAY NOT be introduced until the appropriate phase is reached. This ensures consistent architecture and reduces technical risk.

### III. Test-First (NON-NEGOTIABLE)
Test-driven development is mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced. Quality gates MUST be passed before code is merged.

### IV. Phase Isolation
Each development phase has clearly defined boundaries and requirements. Features developed in later phases MUST NOT leak into earlier phases. This ensures clean architectural progression and maintainable codebase. Critical: Existing Phase II Todo backend implementation (authentication, database models, and Todo CRUD APIs) MUST remain 100% intact and unchanged in Phase III.

### V. Minimal Viable Architecture
Start with the simplest architecture that meets current phase requirements. Additional complexity MUST be justified and aligned with the current phase's approved technology stack.

## Technology Matrix

### Phase I: In-Memory Console Application
- **Scope**: In-memory console application only
- **Backend**: Python console application (in-memory storage)
- **Database**: None (in-memory only)
- **Frontend**: Console/terminal interface only
- **Authentication**: None required
- **Architecture**: Single-process console application

### Phase II: Full-Stack Web Application
- **Backend**: Python REST API
- **Database**: Neon Serverless PostgreSQL
- **ORM/Data layer**: SQLModel or equivalent
- **Frontend**: Next.js (React, TypeScript)
- **Authentication**: Better Auth (signup/signin)
- **Architecture**: Full-stack web application
- **Rules**: Authentication is allowed starting Phase II; Web frontend is allowed starting Phase II; Neon PostgreSQL is allowed starting Phase II

### Phase III: AI-Powered Chatbot Layer
- **Focus**: AI-powered natural language interface for Todo management
- **Backend**: FastAPI extending existing Phase II backend with /api/chat endpoint
- **AI Frameworks**: OpenAI Agents SDK (Agent + Runner)
- **Protocol**: Model Context Protocol (MCP) Server using Official MCP SDK
- **Data Models**:
  - Conversation: id, user_id, created_at, updated_at
  - Message: id, conversation_id, user_id, role, content, created_at
  - Use existing Todo model from Phase II (NO modifications allowed)
- **MCP Tools**:
  - add_task: Exposes existing Todo service via MCP
  - list_tasks: Exposes existing Todo service via MCP
  - update_task: Exposes existing Todo service via MCP
  - complete_task: Exposes existing Todo service via MCP
  - delete_task: Exposes existing Todo service via MCP
- **UI Framework**: OpenAI ChatKit (basic, minimal UI only)
- **Architecture**: Stateless AI chat layer on top of existing Todo system
- **Rules**:
  - NO modifications to existing Todo routes, models, or services
  - NO breaking changes to existing deployments
  - AI agents must NEVER access database directly
  - MCP tools must be stateless and validate user ownership
  - All state must be persisted in database
  - Backend must remain stateless
  - Tools must persist all changes to DB and return structured responses
  - Agent behavior: Interpret natural language → Select MCP tools → Execute → Return response

## Development Constraints

### Technology Restrictions
- Technologies MUST align with the current development phase
- Unauthorized technologies MAY NOT be introduced until appropriate phase
- Frameworks and libraries MUST be approved for current phase
- Third-party services MUST comply with phase requirements

### Architecture Standards
- Systems MUST be designed to accommodate phase transitions
- Code MUST be structured to allow for evolution from Phase I to Phase II to Phase III
- Data models MUST be compatible with existing PostgreSQL schema
- Authentication MUST use existing Phase II implementation
- Phase III implementation MUST NOT modify existing Phase II functionality

### Phase III Specific Constraints
- **NO modifications to existing Todo routes, models, or services**
- **NO breaking changes to existing deployments**
- **Existing Todo functionality (add/update/delete/list) must remain 100% intact**
- AI agents MUST interact with Todos only via MCP tools (never direct database access)
- All state changes MUST go through existing Todo services via MCP tools
- MCP tools MUST validate user ownership of Todo items before modification

## Development Workflow

### Phase Compliance Verification
- All PRs/reviews MUST verify compliance with current phase requirements
- Technology stack adherence MUST be validated during code reviews
- Architecture decisions MUST align with approved phase technology matrix
- Migration paths to subsequent phases MUST be considered
- Phase III: Verify no modifications were made to existing Phase II Todo functionality

### Quality Assurance
- Code quality standards apply across all phases
- Testing requirements remain consistent regardless of phase
- Documentation MUST reflect current phase architecture
- Performance considerations MUST account for phase-appropriate scale
- AI agent behavior MUST be thoroughly tested for correct Todo management

## Governance

Constitution supersedes all other practices; Amendments require documentation, approval, and migration plan. All development activities MUST comply with the current phase requirements. Complexity MUST be justified according to the current phase's approved technology stack. Use project guidance documents for runtime development decisions.

**Version**: 1.2.0 | **Ratified**: 2025-01-18 | **Last Amended**: 2026-02-04
