# 📄 Multi-PDF RAG Question Answering System

A Retrieval-Augmented Generation (RAG) application that allows users to upload multiple PDF documents and ask questions about their content using LLM AI model.

## 🚀 Features

- **Multi-PDF Support**: Upload and process multiple PDF documents simultaneously
- **Intelligent Question Answering**: Ask natural language questions about document content
- **Source Attribution**: Answers include source document and page references
- **Vector Search**: Uses FAISS for efficient similarity search
- **Modern UI**: Clean Streamlit interface for easy interaction

##  Architecture

### System Workflow

![System Architecture](arc.png)

The application follows a modular RAG architecture:

```
rag_multi_pdf/
├── rag/
│   ├── pdf_loader.py      # PDF document processing
│   ├── text_splitter.py   # Text chunking for embeddings
│   ├── vector_store.py    # FAISS vector database
│   ├── rag_chain.py       # LangChain RAG pipeline
│   └── prompt.py          # System prompts
├── app.py                 # Streamlit web interface
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── arc.png               # System workflow diagram
└── README.md             # This file
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.12 or higher
- Google API key for Gemini AI and **You can use any llm api key but need to change in rag_chain file to calling method and model name**

- **Best recomandation is OpenAI LLM**
```bash
## 1️⃣ Install OpenAI + LangChain OpenAI
pip install openai langchain-openai
#2️⃣ Set API key (.env)
OPENAI_API_KEY=your_openai_api_key_here
```
### 🔁 PART 1: Change Embeddings in file name rag/vector_store.py
```bash
from langchain_community.embeddings import HuggingFaceInstructEmbeddings

embeddings = HuggingFaceInstructEmbeddings(
    model_name="hkunlp/instructor-base"
)

## ===============To =======================
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

def create_vector_store(docs):
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"   # recommended
    )

    return FAISS.from_documents(docs, embeddings)

```

####🔁 PART 2: Change Question–Answering LLM rag/rag_chain.py
```bash
from langchain_google_genai import ChatGoogleGenerativeAI
# ======to========
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
        model="gpt-4o-mini",   # cheap & good
        temperature=0.0
    )


### Step 1: Clone or Download

```bash
# If using git
git clone <repository-url>
cd rag_multi_pdf

# Or download and extract the project files
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

1. Create a `.env` file in the project root (if not exists)
2. Add your Google API key:

```envMulti-PDF Question Answering SystemMulti-PDF Question Answering System
GOOGLE_API_KEY="your_google_api_key_here"
HUGGINGFACE_API_KEY="your_huggingface_key_here"
```

#### **Getting API Keys:**
###### Question & Answers
- **Google API Key**: Visit [Google AI Studio](https://makersuite.google.com/app/apikey)

######





      Embedding
- **HuggingFace API Key**: Visit [HuggingFace Tokens](https://huggingface.co/settings/tokens)

## 🚀 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Interface

1. **Upload PDFs**: Use the sidebar to upload one or more PDF documents
2. **Process Documents**: Click "Process Documents" to index the content
3. **Ask Questions**: Enter questions in the main input field
4. **Get Answers**: Receive AI-generated answers with source citations

### Example Questions

- "What are the main findings in the research?"
- "Summarize the methodology used in the study"
- "What are the key recommendations?"
- "Compare the results across different documents"

## 🔧 Configuration

### Model Settings

The application uses Google's Gemini 2.5 Flash model by default. You can modify the model in `rag/rag_chain.py`:

```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # Change model here
    temperature=0.0            # Adjust creativity (0.0-1.0)
)
```

### Retrieval Settings

Adjust the number of document chunks retrieved in `rag/rag_chain.py`:

```python
retriever = vector_store.as_retriever(search_kwargs={"k": 8})  # Change k value
```

## 📁 Project Structure Details

### Core Components

- **`app.py`**: Main Streamlit application with UI logic
- **`rag/pdf_loader.py`**: Handles PDF text extraction using PyPDF
- **`rag/text_splitter.py`**: Splits documents into chunks for embedding
- **`rag/vector_store.py`**: Creates and manages FAISS vector database
- **`rag/rag_chain.py`**: Implements the RAG pipeline with LangChain
- **`rag/prompt.py`**: Contains system prompts for the AI model

### Data Flow

1. **Upload**: PDFs uploaded via Streamlit interface
2. **Extract**: Text extracted from PDF pages with metadata
3. **Chunk**: Text split into manageable chunks
4. **Embed**: Chunks converted to vector embeddings
5. **Store**: Embeddings stored in FAISS vector database
6. **Query**: User questions processed and relevant chunks retrieved
7. **Generate**: AI generates answers using retrieved context

## 🔍 Troubleshooting

### Common Issues

**1. API Key Errors**
```
Error: Invalid API key
```
- Verify your Google API key in `.env`
- Ensure the key has proper permissions

**2. PDF Processing Issues**
```
No readable text found
```
- Check if PDFs contain text (not just images)
- Try OCR tools for scanned documents

**3. Memory Issues**
```
Out of memory error
```
- Reduce chunk size in text splitter
- Process fewer documents at once

**4. Import Errors**
```
ModuleNotFoundError
```
- Ensure virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

### Performance Tips

- **Large Documents**: Process documents in smaller batches
- **Response Speed**: Reduce retrieval chunks (k parameter)
- **Memory Usage**: Adjust chunk size and overlap settings

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the configuration settings
3. Ensure all dependencies are properly installed
4. Verify API keys are valid and active

## 🔮 Future Enhancements

- Support for additional document formats (Word, PowerPoint)
- OCR integration for scanned documents
- Chat history and conversation memory
- Document comparison features
- Advanced filtering and search options
- Multi-language support
