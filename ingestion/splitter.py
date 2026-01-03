from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema import Document

def split_documents(
        documents: list[Document],
        chunk_size: int = 1000,
        chunk_overlap: int = 100,
) -> list[Document] :
    
    splitter = RecursiveCharacterTextSplitter( chunk_size= chunk_size, chunk_overlap=chunk_overlap)
    chunks = splitter.split_documents(documents)

    return chunks
    
