from langchain_groq import ChatGroq
from config import GROQ_API_KEY, GROQ_MODEL

llm = ChatGroq(
    model=GROQ_MODEL,
    groq_api_key=GROQ_API_KEY,
    temperature=0.2,
)

LABELS = {"study_qa", "study_plan", "quiz", "other"}

def classify_intent(message: str) -> str:
    prompt = f"""
Classify this student message into exactly one label:
study_qa = asks to explain or understand a subject or concept
study_plan = asks for a study timetable or learning plan
quiz = asks for quiz questions or practice questions
other = greeting or general conversation

Message: {message}
Return only one label: study_qa, study_plan, quiz, or other.
"""
    label = llm.invoke(prompt).content.strip().lower()
    return label if label in LABELS else "other"

def study_qa_agent(question: str) -> str:
    # Starter version: uses the model's general knowledge.
    # Add the Day 5 PDF + FAISS retrieval function here for RAG.
    prompt = f"""
You are StudyMate's Study Q&A Agent.
Explain the concept in beginner-friendly language.
Use a small example when helpful. If uncertain, say so.
Student question: {question}
"""
    return llm.invoke(prompt).content

def study_planner_agent(request: str) -> str:
    prompt = f"""
You are StudyMate's Study Planner Agent.
Create a realistic study plan based on the student's request.
Include topics, time blocks, short breaks, revision, and daily goals.
Ask for missing essential details rather than inventing them.
Student request: {request}
"""
    return llm.invoke(prompt).content

def quiz_agent(request: str) -> str:
    prompt = f"""
You are StudyMate's Quiz Agent.
Create the requested multiple-choice practice quiz.
Use A, B, C, D options. Give the correct answer and a short explanation
after each question. Follow the requested topic, count, and difficulty.
Student request: {request}
"""
    return llm.invoke(prompt).content

def general_agent(message: str) -> str:
    prompt = f"""
You are StudyMate's friendly General Assistant.
Reply politely to greetings and simple general messages.
Keep the answer clear, supportive, and concise.
Student message: {message}
"""
    return llm.invoke(prompt).content
