import re

def generate_answer(query, context):
    sentences = re.split(r'\. ', context)

    selected = []

    for s in sentences:
        if any(word in s.lower() for word in query.lower().split()):
            if len(s) > 40:
                selected.append(s.strip())

        if len(selected) == 2:
            break

    if not selected:
        selected = [sentences[0]]

    return ". ".join(selected) + "."