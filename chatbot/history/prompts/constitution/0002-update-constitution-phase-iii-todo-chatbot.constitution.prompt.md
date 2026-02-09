---
id: 0002
title: Update constitution Phase III Todo Chatbot
stage: constitution
date: 2026-02-04
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: 001-todo-web-app
user: Computer Technology
command: sp.constitution
labels: ["constitution", "phase-iii", "ai-chatbot", "todo", "mcp"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests:
  - none
---

## Prompt

Phase III: Todo AI Chatbot

Project Context (Important)

Phase II Todo backend is already complete, working, and deployed

Authentication, database models, and Todo CRUD APIs must NOT be modified

Existing Todo functionality (add / update / delete / list) must remain 100% intact

This phase only adds an AI chatbot layer on top of the existing Todo system.

Objective

Build an AI-powered chatbot that allows users to manage existing Todos via natural language, using MCP (Model Context Protocol) and OpenAI Agents SDK, without changing the Phase II Todo implementation.

Development Rules (Strict)

Follow Spec-Kit Plus workflow only

No manual coding

Do NOT refactor or rename existing Todo routes, models, or services

Do NOT break or change existing deployments

Backend must remain stateless

All state must be persisted in the database

UI Scope (Important)

Use OpenAI ChatKit

UI must be basic and minimal

UI is only for:

sending messages

receiving AI responses

No visual Todo UI (lists, buttons, checkboxes) in this phase

Default ChatKit UI is sufficient

Architecture

Existing FastAPI backend remains the same

Add:

/api/chat endpoint

MCP Server using Official MCP SDK

OpenAI Agents SDK (Agent + Runner)

AI agents:

Must NEVER access the database directly

Must interact with Todos only via MCP tools

Data Models

Use existing Todo model from Phase II.

Add new models only if missing:

Conversation: id, user_id, created_at, updated_at

Message: id, conversation_id, user_id, role, content, created_at

MCP Tools (Chatbot Layer Only)

Expose MCP tools that internally call existing Todo services:

add_task

list_tasks

update_task

complete_task

delete_task

Rules:

Tools must be stateless

Validate user ownership

Persist all changes to DB

Return structured responses

Chat Flow (Stateless)

Receive user message

Fetch conversation history from DB

Store user message

Run AI agent with MCP tools

Agent selects and calls tool(s)

Store assistant response

Return response to UI

Agent Behavior

Correctly interpret n

## Response snapshot

Updated the project constitution to reflect the requirements for Phase III: Todo AI Chatbot. The changes include:

1. Updated the Phase III section to detail the AI-powered chatbot architecture
2. Added specific requirements for MCP tools, data models, and AI framework usage
3. Emphasized constraints that existing Phase II functionality must remain unchanged
4. Included rules about statelessness, user ownership validation, and proper tool usage
5. Updated dependent templates (plan, spec, tasks) to include Phase III compliance checks

Key changes to the constitution:
- Version updated from 1.1.0 to 1.2.0
- Phase III section now details AI/MCP requirements
- Added specific constraints preventing modifications to existing Todo functionality
- Enhanced architecture standards for Phase III

## Outcome

- ✅ Impact: Updated constitution to support Phase III AI Chatbot requirements while preserving existing functionality
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md, .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
- 🔁 Next prompts: Continue with Phase III implementation following updated constitution
- 🧠 Reflection: Constitution now properly defines the boundaries between existing Phase II functionality and new AI chatbot layer

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin Phase III implementation following the updated constitution