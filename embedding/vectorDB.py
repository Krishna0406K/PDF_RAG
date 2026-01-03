from langchain_community.vectorstores import FAISS
import os
from langchain.schema import Document
from embedding.embeddings import get_embed_model

VECTOR_DB_DIR = "../embedding"

def create_or_load_doc(chunks: list[Document]):
    embedding = get_embed_model()

    vectorstore = FAISS.from_documents(
        documents = chunks,
        embedding = embedding,
        persist_dir = VECTOR_DB_DIR
    )

    vectorstore.persist()
    return vectorstore

def load_vectorstore():
    embedding = get_embed_model()

    return FAISS(
        persist_dir = VECTOR_DB_DIR,
        embedding_func = embedding
    )