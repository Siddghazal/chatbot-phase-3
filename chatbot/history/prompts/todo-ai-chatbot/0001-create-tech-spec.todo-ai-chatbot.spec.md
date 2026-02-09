---
id: 0001
title: Create tech spec for Todo AI Chatbot
stage: spec
date: 2026-02-04
surface: agent
model: Claude Sonnet 4.5
feature: todo-ai-chatbot
branch: 001-todo-web-app
user: Computer Technology
command: sp.specify
labels: ["spec", "ai-chatbot", "todo", "mcp", "fastapi"]
links:
  spec: specs/todo-ai-chatbot/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/todo-ai-chatbot/spec.md
tests:
  - none
---

## Prompt

The constitution for Phase III: Todo AI Chatbot is already finalized and approved.
Do NOT restate, rewrite, or modify the constitution.

Your task is to produce a clear, structured technical specification that follows the constitution exactly.

Context (Read Carefully)

Phase II Todo backend is already completed, deployed, and stable

Todo CRUD, authentication, database models already exist

Phase III adds AI chatbot functionality only

The chatbot will reuse existing Todo functionality

This is not a redesign or refactor of Phase II

What You Must Specify

Create a detailed technical specification covering the following:

1. System Components

Specify the responsibilities and boundaries of:

ChatKit frontend

FastAPI backend

Chat API endpoint

OpenAI Agents SDK (agent + runner)

MCP server

Database (Neon PostgreSQL)

2. Chat API Specification

Define clearly:

Endpoint: POST /api/chat (or /api/{user_id}/chat if required by auth)

Request payload structure

Response payload structure

How conversation_id is handled (new vs existing)

Stateless request lifecycle

3. Conversation Flow (Step-by-Step)

Specify the exact runtime flow:

Receive user message

Load conversation history from DB

Append new user message

Run agent with MCP tools

Persist assistant message

Return response to frontend

4. MCP Server & Tools

For each MCP tool, specify:

Tool name

Purpose

Input parameters

Output schema

Which existing Todo service/function it maps to

Tools required:

add_task

list_tasks

update_task

complete_task

delete_task

5. AI Agent Behavior

Specify:

Intent detection rules

Tool selection logic

Confirmation response format

Error handling behavior

Constraints (agent cannot access DB directly)

6. Data Models

Specify schemas for:

Conversation

Message

Clarify that:

Todo / Task model already exists

No breaking changes allowed to Phase II models

7. Frontend (ChatKit)

Specify:

Minimal chat UI only

Message input + response display

No visual Todo UI

No business logic in frontend

8. Environment Variables

List required environment variables:

OpenAI / ChatKit keys

Database URL

Auth-related variables
Clarify which ones are new and which are reused from Phase II

9. Non-Goals (Important)

Explicitly state what is out of scope:

Visual Todo UI

Refactoring Phase II

## Response snapshot

Created a comprehensive technical specification for the Phase III Todo AI Chatbot that follows the constitution exactly. The specification covers:

1. System Components: Detailed responsibilities and boundaries for each component
2. Chat API Specification: Defined POST /api/chat endpoint with request/response structures
3. Conversation Flow: Step-by-step runtime flow from message receipt to response
4. MCP Server & Tools: Five specific tools (add_task, list_tasks, update_task, complete_task, delete_task) with parameters and mappings
5. AI Agent Behavior: Intent detection, tool selection, response format, and constraints
6. Data Models: Schemas for Conversation and Message tables, preserving existing Todo model
7. Frontend Requirements: Minimal ChatKit UI specifications
8. Environment Variables: Both reused and new variables for Phase III
9. Non-Goals: Explicitly defined out-of-scope items

The specification ensures that existing Phase II functionality remains unchanged while adding the AI chatbot layer on top.

## Outcome

- ✅ Impact: Created comprehensive technical spec for Phase III Todo AI Chatbot
- 🧪 Tests: none
- 📁 Files: specs/todo-ai-chatbot/spec.md
- 🔁 Next prompts: Proceed with Phase III implementation following the specification
- 🧠 Reflection: Specification aligns perfectly with constitution requirements and preserves Phase II integrity

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin Phase III implementation using this specification