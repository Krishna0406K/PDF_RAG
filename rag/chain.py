from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain.chain import RetrievalQA
from rag.prompt import POLICY_PROMPT

def build_rag_chain(retriever):
    chat_model = HuggingFaceEndpoint(
    repo_id= "deepseek-ai/DeepSeek-R1-0528",
    task= "text-generation"
)
    llm = ChatHuggingFace(llm=chat_model)

    qa_chain = RetrievalQA.from_chain_type(
        llm = llm,
        retriever = retriever,
        chain_type_kwargs={
            "prompt": POLICY_PROMPT,  
        },
        return_source_documents = True
    )

    return qa_chain
