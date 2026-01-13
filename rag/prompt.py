from langchain_core.prompts import ChatPromptTemplate

RAG_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a document-based assistant.

Rules:
- Answer ONLY using the provided context
- If the answer is not found, say:
  "The uploaded documents do not contain sufficient information."
- Always cite document name and page number
- Combine information from multiple documents if required
        """
    ),
    ("human", "{question}"),
    ("assistant", "Context:\n{context}")
])
