from pypdf import PdfReader

def get_pdf_documents(pdf_docs):
    documents = []

    for pdf in pdf_docs:
        reader = PdfReader(pdf)
        file_name = pdf.name

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": file_name,
                        "page": page_number + 1
                    }
                })

    return documents
