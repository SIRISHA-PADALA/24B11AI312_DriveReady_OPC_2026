# Day 7 — VS Code Setup and Agentic AI Workflow

## Overview

This folder contains the Day 7 project work for the DriveReady Agentic AI learning track.

The practical project stored here is **StudyMate AI — Smart Study Planner**. It is a starter implementation that uses LangGraph to route a student's message to one of four specialized AI agents.

## StudyMate AI

StudyMate AI supports these request types:

1. **Study Q&A Agent** — explains academic concepts in beginner-friendly language.
2. **Study Planner Agent** — creates daily or weekly study plans.
3. **Quiz Agent** — generates multiple-choice practice questions with answers and explanations.
4. **General Agent** — responds to greetings and general messages.

## Workflow

```text
Student message
      |
      v
Intent classifier
      |
      v
LangGraph conditional routing
      |
      +---- Study Q&A Agent
      +---- Study Planner Agent
      +---- Quiz Agent
      +---- General Agent
      |
      v
Response to student
```

## Concepts practised

- Setting up a Python project in VS Code.
- Using a Python virtual environment.
- Managing dependencies with `requirements.txt`.
- Keeping API keys in a local `.env` file.
- Defining shared workflow state with `TypedDict`.
- Creating LangGraph nodes and conditional edges.
- Routing a request to the appropriate agent.

## Project files

The implementation is in the **[StudyMate-AI](./StudyMate-AI/)** folder.

- `app.py` — command-line interface.
- `agents.py` — intent classifier and specialized agents.
- `graph.py` — shared state, nodes, and routing.
- `config.py` — Groq model and environment configuration.
- `requirements.txt` — Python dependencies.
- `.env.example` — template for local API-key configuration.
- `README.md` — project-specific setup instructions.

## Run the project

Open a terminal inside `Day-7/StudyMate-AI` and run these commands on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your own Groq API key, and then run:

```powershell
python app.py
```

## Current scope and limitations

- This is a starter version of StudyMate AI.
- The Q&A agent currently uses the LLM directly. The Day 5 PDF-based RAG pipeline (PDF extraction, chunking, embeddings, FAISS indexing, and retrieval) still needs to be integrated.
- Chat history and persistent study plans are not implemented.
- This version demonstrates intent-based routing; it does not yet implement a human-approval step, checkpoint/resume flow, or a separate operations agent.

## Security

Never commit your actual `.env` file or expose your Groq API key. Only the `.env.example` template belongs in the repository.
