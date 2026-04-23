from langchain_chroma import Chroma
from src.embeddings import LocalEmbeddings

def get_retriever():
    embedding = LocalEmbeddings()

    vectordb = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embedding
    )

    return vectordb.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 5, "fetch_k": 10}
    )