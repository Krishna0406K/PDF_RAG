from fastapi import FastAPI
from ingestion.loader import load_pdf
from ingestion.splitter import split_documents
from embedding.vectorDB import create_or_load_doc, load_vectorstore
from rag.retriever import get_retriever
from rag.chain import build_rag_chain

app = FastAPI()

# Build index on startup
documents = load_pdf("../notebooks/deeplearningbook.pdf")
chunks = split_documents(documents)
vectorstore = create_or_load_doc(chunks)
retriever = get_retriever(vectorstore)
qa_chain = build_rag_chain(retriever)

@app.post("/ask")
def ask_policy(question: str):
    result = qa_chain(question)

    return {
        "answer": result["result"],
        "sources": [
            {
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page")
            }
            for doc in result["source_documents"]
        ]
    }
