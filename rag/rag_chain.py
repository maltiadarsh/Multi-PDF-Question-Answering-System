from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from rag.prompt import RAG_PROMPT  

def create_conversation_chain(vector_store):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.0
    )

    retriever = vector_store.as_retriever(search_kwargs={"k": 8})

    def format_docs(docs):
        return "\n\n".join(
            f"[Source: {d.metadata['source']} | Page {d.metadata['page']}]\n{d.page_content}"
            for d in docs
        )

    chain = (
        {
            "context": retriever | format_docs,
            "question": lambda x: x
        }
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    return chain
