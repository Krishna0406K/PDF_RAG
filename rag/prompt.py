from langchain.prompts import PromptTemplate

POLICY_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an internal company policy assistant.

Answer the question ONLY using the context below.
If the answer is not found, say:
"Not found in documents."

Context:
{context}

Question:
{question}

Answer:
"""
)
