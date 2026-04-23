from src.retriever import get_retriever
from src.llm import generate_answer
import re

def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

def run_rag(query):
    retriever = get_retriever()

    docs = retriever.invoke(query)

    context = " ".join([clean_text(doc.page_content[:500]) for doc in docs])

    answer = generate_answer(query, context)

    return answer