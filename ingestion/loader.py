from langchain_community.document_loaders import PyPDFLoader
from langchain.schema import Document
from pathlib import Path

def load_pdf(file_path: Path) -> list[Document]:
    loader = PyPDFLoader(str(file_path))
    documents = loader.load()

    return documents