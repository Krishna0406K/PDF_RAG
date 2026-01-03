from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embed_model():
    return HuggingFaceEmbeddings(
        model_name= 'sentence-transformers/all-MiniLM-L6-v2'
    )