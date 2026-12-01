from graph import build_studymate_graph

def main():
    graph = build_studymate_graph()
    print("\nStudyMate AI — Smart Study Planner")
    print("Try: Explain Python lists | Make a 3-day study plan | Quiz me on loops")
    print("Type 'exit' to stop.\n")

    while True:
        message = input("You: ").strip()
        if message.lower() in {"exit", "quit"}:
            print("StudyMate: Happy learning!")
            break
        if not message:
            continue
        result = graph.invoke({"message": message, "intent": "", "reply": ""})
        print(f"\nStudyMate: {result['reply']}\n")

if __name__ == "__main__":
    main()
