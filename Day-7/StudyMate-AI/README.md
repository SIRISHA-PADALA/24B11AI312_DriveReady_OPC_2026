# StudyMate AI — Smart Study Planner

A beginner-friendly Agentic AI starter project with four specialized roles:

1. **Study Q&A Agent** — explains academic concepts.
2. **Study Planner Agent** — creates daily or weekly study plans.
3. **Quiz Agent** — creates MCQ practice questions with answers.
4. **General Agent** — handles greetings and general conversation.

LangGraph classifies each student message, routes it to the appropriate agent, and returns the response.

## Setup (Windows PowerShell)

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and add your Groq API key.

4. Run:

```powershell
python app.py
```

Try:
- Explain Python lists with an example.
- Create a 3-day study plan for Python loops.
- Give me 5 MCQs about Python functions.
- Hello!

## Project structure

- `app.py` — command-line chat loop
- `agents.py` — intent classifier and four specialized agents
- `graph.py` — LangGraph state and routing
- `config.py` — environment-based Groq configuration
- `requirements.txt` — dependencies
- `.env.example` — API-key template

## Important

This is a starter version. The Q&A agent currently uses the LLM directly. Integrate your Day 5 PDF extraction, chunking, embeddings, FAISS index, and retrieval function to restore PDF-based RAG. Chat history and persistent study plans are not implemented yet. Never commit your actual `.env` file or API key.
