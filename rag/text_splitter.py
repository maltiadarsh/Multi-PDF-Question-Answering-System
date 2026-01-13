from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def get_text_chunks(documents):
    

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=120
    )

    chunked_documents = []

    for doc in documents:
        chunks = splitter.split_text(doc["text"])

        for chunk in chunks:
            chunked_documents.append(
                Document(
                    page_content=chunk,
                    metadata={
                        "source": doc["metadata"]["source"],
                        "page": doc["metadata"]["page"]
                    }
                )
            )

    return chunked_documents
