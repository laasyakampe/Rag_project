Overview

This project implements a Retrieval-Augmented Generation (RAG) based customer support assistant.  
It answers user queries using a PDF knowledge base and ensures accuracy through semantic retrieval and Human-in-the-Loop (HITL) escalation.

 Features
- PDF-based question answering  
- Semantic search using embeddings  
- Vector storage with ChromaDB  
- Workflow control using LangGraph  
- Confidence-based routing  
- Human-in-the-Loop (HITL) support  
- Escalation logging  

 Technologies Used
- Python  
- LangChain  
- LangGraph  
- ChromaDB  
- Sentence Transformers  
- Transformers  
- PyPDF  

---

## 📂 Project Structure
```

src/
├── loader.py
├── chunker.py
├── embeddings.py
├── retriever.py
├── rag_pipeline.py
├── graph.py
├── hitl.py

main.py
requirements.txt

```

---

## ⚙️ Installation

1. Clone the repository:
```

git clone https://github.com/laasyakampe/Rag_project
cd rag_bot

```

2. Create virtual environment:
```

python -m venv venv
venv\Scripts\activate   # Windows

```

3. Install dependencies:
```

pip install -r requirements.txt

```

---

## ▶️ Usage

Run the application:
```

python main.py

```

Enter your query when prompted.

---

## 🔄 System Flow
- Load PDF → Chunking → Embeddings → ChromaDB  
- Query → Retrieval → Answer Generation  
- Confidence Check → Answer or HITL  

---

## 👤 Human-in-the-Loop (HITL)
- Triggered when confidence is low  
- Human provides correct answer  
- Interaction is logged in `escalation_log.txt`  

---

## 📄 Example

**Input:**  
What is an Operating System?

**Output:**  
The system retrieves relevant content and generates an accurate answer.

---

## ⚠️ Limitations
- Depends on quality of PDF data  
- Rule-based answer generation  
- Basic confidence scoring  

---

 🔮 Future Scope
- Integration with advanced LLMs  
- Web-based interface  
- Multi-document support  
- Improved confidence scoring  
- Learning from logs  

