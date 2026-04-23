from src.graph import build_graph

app = build_graph()

query = input("Enter your question: ")

state = {
    "query": query,
    "answer": "",
    "confidence": False
}

result = app.invoke(state)

print("\n🤖 Final Answer:\n")
print(result["answer"])