from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from agents import (
    classify_intent,
    study_qa_agent,
    study_planner_agent,
    quiz_agent,
    general_agent,
)

class StudyState(TypedDict):
    message: str
    intent: str
    reply: str

def classify_node(state: StudyState):
    return {"intent": classify_intent(state["message"])}

def study_qa_node(state: StudyState):
    return {"reply": study_qa_agent(state["message"])}

def planner_node(state: StudyState):
    return {"reply": study_planner_agent(state["message"])}

def quiz_node(state: StudyState):
    return {"reply": quiz_agent(state["message"])}

def general_node(state: StudyState):
    return {"reply": general_agent(state["message"])}

def route_by_intent(state: StudyState) -> Literal["study_qa", "study_plan", "quiz", "other"]:
    intent = state["intent"]
    if intent in {"study_qa", "study_plan", "quiz"}:
        return intent
    return "other"

def build_studymate_graph():
    workflow = StateGraph(StudyState)
    workflow.add_node("classify", classify_node)
    workflow.add_node("study_qa", study_qa_node)
    workflow.add_node("study_plan", planner_node)
    workflow.add_node("quiz", quiz_node)
    workflow.add_node("other", general_node)

    workflow.add_edge(START, "classify")
    workflow.add_conditional_edges(
        "classify",
        route_by_intent,
        {
            "study_qa": "study_qa",
            "study_plan": "study_plan",
            "quiz": "quiz",
            "other": "other",
        },
    )
    for node in ["study_qa", "study_plan", "quiz", "other"]:
        workflow.add_edge(node, END)

    return workflow.compile()
