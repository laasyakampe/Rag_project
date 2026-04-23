from langgraph.graph import StateGraph, END
from src.rag_pipeline import run_rag
from src.hitl import check_confidence, human_intervention

# -------------------------------
# PROCESS NODE
# -------------------------------
def process_node(state):
    query = state["query"]

    # Generate answer from RAG
    answer = run_rag(query)

    # Check confidence
    confidence = check_confidence(query, answer)

    state["answer"] = answer
    state["confidence"] = confidence

    return state


# -------------------------------
# ANSWER NODE
# -------------------------------
def answer_node(state):
    # Just return the answer as is
    return state


# -------------------------------
# HITL NODE
# -------------------------------
def hitl_node(state):
    query = state["query"]
    system_answer = state["answer"]

    # Ask human
    human_answer = human_intervention(query, system_answer)

    state["answer"] = human_answer
    state["source"] = "human"

    return state


# -------------------------------
# ROUTER
# -------------------------------
def router(state):
    if state["confidence"]:
        return "answer"
    else:
        return "hitl"


# -------------------------------
# BUILD GRAPH
# -------------------------------
def build_graph():
    graph = StateGraph(dict)

    # Add nodes
    graph.add_node("process", process_node)
    graph.add_node("answer", answer_node)
    graph.add_node("hitl", hitl_node)

    # Entry point
    graph.set_entry_point("process")

    # Conditional routing
    graph.add_conditional_edges(
        "process",
        router,
        {
            "answer": "answer",
            "hitl": "hitl"
        }
    )

    # End connections
    graph.add_edge("answer", END)
    graph.add_edge("hitl", END)

    return graph.compile()