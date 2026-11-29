# 🤖 Day 6 – Multi-Agent AI System | StudyMate AI

## 📌 Overview

Day 6 focuses on building a **Multi-Agent AI System** using LangChain, Groq, and LangGraph.

As part of the StudyMate AI – Smart Study Planner project, multiple specialized AI agents are developed to handle different student requirements.

Each agent has a specific responsibility, allowing the system to provide more organized and task-oriented responses.

## 🎯 Objectives

- Understand the concept of Multi-Agent AI Systems.
- Implement intent classification.
- Create specialized AI agents.
- Connect LLMs using Groq.
- Learn how LangGraph manages agent workflows.

## 🧠 Agents Implemented

### 1. Study Q&A Agent
- Answers students' academic questions.
- Uses the RAG knowledge base developed on Day 5.
- Retrieves relevant information from uploaded PDF notes.
- Generates context-based answers.

### 2. Study Planner Agent
- Creates daily and weekly study schedules.
- Divides topics into manageable study sessions.
- Includes breaks and revision time.
- Helps students organize their learning activities.

### 3. Quiz Agent
- Generates practice questions based on student requests.
- Provides multiple-choice options.
- Includes correct answers and explanations.
- Supports student self-assessment.

### 4. General Agent
- Handles greetings and general conversations.
- Provides friendly responses.
- Encourages students in their learning journey.

## 🔍 Intent Classification

The system identifies the student's message and classifies it into one of four categories:

| Intent | Purpose |
|---|---|
| `study_qa` | Academic questions |
| `study_plan` | Study schedule requests |
| `quiz` | Practice quiz requests |
| `other` | Greetings and general messages |

A prompt-based intent classifier using the Groq LLM is implemented.

## 🏗️ System Architecture

```text
        Student Message
               |
               v
       Intent Classifier
               |
       Agent Selection
               |
   +-----------+-----------+
   |           |           |
Study Q&A  Study Planner  Quiz Agent
   |           |           |
   +-----------+-----------+
               |
         General Agent
               |
               v
        Final Response
```

*The complete LangGraph routing workflow is planned as the next implementation step.*

## 🛠️ Technologies Used

- Python
- Google Colab
- Groq API
- LangChain
- LangGraph
- Pydantic
- Sentence Transformers
- FAISS
- Retrieval-Augmented Generation (RAG)

## 📦 Installation

```bash
pip install -U langchain langchain-groq langgraph pydantic sentence-transformers faiss-cpu pymupdf
```

## 🔑 API Configuration

The Groq API key is securely accessed through Google Colab Secrets.

```python
from google.colab import userdata

GROQ_API_KEY = userdata.get("GROQ_API_KEY")
```

## ✅ Implementation Status

- [x] Groq LLM connection
- [x] Intent classification
- [x] Study Q&A Agent
- [x] Study Planner Agent
- [x] Quiz Agent
- [x] General Agent
- [x] LangGraph component imports
- [ ] Define shared agent state
- [ ] Create LangGraph nodes
- [ ] Implement conditional routing
- [ ] Connect and test the complete workflow

## 🚀 Future Enhancements

- Complete multi-agent orchestration using LangGraph.
- Build an interactive chatbot.
- Add personalized student learning recommendations.
- Integrate learning progress tracking.
- Improve quiz generation and evaluation.

## 🎓 Project Information

**Project:** StudyMate AI – Smart Study Planner  
**Day:** 6  
**Topic:** Multi-Agent AI System  
**Domain:** Generative AI | Agentic AI  
**Status:** In Progress

