from langchain_community.vectorstores import FAISS

def get_retriever(vectorstore: FAISS, k: int = 4):
    return vectorstore.as_retriever(
        search_kwargs={"k": k}
    )