from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceInstructEmbeddings

def create_vector_store(docs):
    embeddings = HuggingFaceInstructEmbeddings(
        model_name="hkunlp/instructor-base"
    )

    return FAISS.from_documents(docs, embeddings)
