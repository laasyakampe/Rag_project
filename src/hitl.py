# src/hitl.py

from datetime import datetime

LOG_FILE = "escalation_log.txt"


def check_confidence(query, answer):
    if not answer:
        return False

    # Rule 1: Answer too short
    if len(answer.strip()) < 50:
        return False

    # Rule 2: Keyword overlap
    query_words = [w for w in query.lower().split() if len(w) > 3]
    match_count = sum(1 for word in query_words if word in answer.lower())

    if match_count < 2:
        return False

    # Rule 3: Weak phrases
    weak_phrases = [
        "not found",
        "not sure",
        "unknown",
        "no information",
        "cannot determine"
    ]

    if any(p in answer.lower() for p in weak_phrases):
        return False

    return True


def log_escalation(query, system_answer, human_answer):
    """
    Logs escalation details into a file
    """
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write("\n==============================\n")
        f.write(f"Time: {datetime.now()}\n")
        f.write(f"Query: {query}\n")
        f.write(f"System Answer: {system_answer}\n")
        f.write(f"Human Answer: {human_answer}\n")
        f.write("==============================\n")


def human_intervention(query, system_answer):
    print("\n⚠️ Low confidence detected. Escalating to human...\n")

    human_answer = input("👤 Enter human response: ")

    # log it
    log_escalation(query, system_answer, human_answer)

    return human_answer