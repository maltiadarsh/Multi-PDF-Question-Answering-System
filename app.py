import streamlit as st
from dotenv import load_dotenv

from rag.pdf_loader import get_pdf_documents
from rag.text_splitter import get_text_chunks
from rag.vector_store import create_vector_store
from rag.rag_chain import create_conversation_chain


def main():
    load_dotenv()

    st.set_page_config(page_title="Multi-PDF RAG QA", page_icon="📄")
    st.header("📄 Multi-PDF Question Answering System")

    if "chain" not in st.session_state:
        st.session_state.chain = None

    user_question = st.text_input("Ask a question about the uploaded documents")

    if user_question:
        if not st.session_state.chain:
            st.warning("Please upload and process documents first.")
        else:
            with st.spinner("Generating answer..."):
                answer = st.session_state.chain.invoke(user_question)
                st.markdown("### ✅ Answer")
                st.write(answer)

    with st.sidebar:
        st.subheader("Upload Project Reports (PDF)")
        pdf_docs = st.file_uploader(
            "Upload PDFs",
            type="pdf",
            accept_multiple_files=True
        )

        if st.button("Process Documents"):
            st.session_state.chain = None  # reset old chain

            if not pdf_docs:
                st.error("Please upload at least one PDF.")
                return

            with st.spinner("Processing PDFs..."):
                documents = get_pdf_documents(pdf_docs)

                if not documents:
                    st.error("No readable text found (possibly scanned PDFs).")
                    return

                chunks = get_text_chunks(documents)
                vector_store = create_vector_store(chunks)
                st.session_state.chain = create_conversation_chain(vector_store)

                st.success("Documents indexed successfully!")


if __name__ == "__main__":
    main()
