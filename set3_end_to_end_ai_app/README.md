# Intelligent Document Assistant

An AI-powered document question-answering application built using FastAPI, Streamlit, LangChain, Google Gemini, Hugging Face embeddings, and FAISS.

The application allows users to upload PDF or TXT documents and ask natural-language questions. It retrieves relevant information from the uploaded documents and generates context-based answers using a Retrieval-Augmented Generation (RAG) workflow.

## 1. Project Overview

The Intelligent Document Assistant simplifies document analysis by allowing users to interact with their documents through a conversational interface.

**Main features:**
- Upload PDF and TXT documents.
- Extract and split document text into smaller chunks.
- Generate text embeddings using Hugging Face.
- Store and retrieve embeddings using FAISS.
- Generate answers using Google Gemini.
- Display document sources with answers.
- Provide REST API endpoints using FastAPI.
- Provide a web interface using Streamlit.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| AI orchestration | LangChain |
| LLM | Google Gemini |
| Embeddings | Hugging Face Sentence Transformers |
| Vector database | FAISS |
| Document processing | PyPDF |
| API communication | REST API, Requests |
| Testing | Pytest |
| Configuration | Python Dotenv |

## 3. System Architecture

The application uses a modular architecture.

1. Streamlit provides the user interface.
2. FastAPI handles document uploads and chat requests.
3. The document service extracts, splits, and embeds document content.
4. FAISS stores document vectors and retrieves relevant chunks.
5. The chat service passes retrieved context to the LangChain prompt.
6. Google Gemini generates the final answer.
7. The API returns the answer and source information to Streamlit.

See [architecture.md](architecture.md) for the system architecture diagram.

## 4. Project Structure

```text
set3_end_to_end_ai_app/
│
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── schemas.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_service.py
│   │   └── chat_service.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── documents/
├── vector_db/
├── tests/
│   └── test_api.py
├── screenshots/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── architecture.md
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.9 or later
- Google Gemini API key
- Git
- Internet connection for model downloads and Gemini API requests

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd set3_end_to_end_ai_app
```

### Step 2: Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
MODEL_NAME=your_supported_gemini_model
TEMPERATURE=0.2
EMBEDDING_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
TOP_K=3
```

Replace the API key and model name with valid values.

**Important:** Never upload your actual `.env` file or API key to GitHub.

## 6. Running the Application

The backend and frontend must run in separate terminals.

### Start the FastAPI backend

```bash
uvicorn app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### Start the Streamlit frontend

Open another terminal and activate the virtual environment.

```bash
streamlit run frontend/streamlit_app.py
```

Frontend URL:

http://localhost:8501

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check backend status |
| POST | /upload | Upload and process a document |
| POST | /chat | Ask questions about indexed documents |

### Health Check

```http
GET /health
```

### Upload Document

```http
POST /upload
```

Accepts PDF and TXT files.

### Chat

```http
POST /chat
```

Example request:

```json
{
  "question": "What information is available in the document?"
}
```

Example response structure:

```json
{
  "question": "What information is available in the document?",
  "answer": "Generated answer based on the retrieved context.",
  "sources": [
    {
      "source": "sample.pdf",
      "page": 1
    }
  ]
}
```

## 8. RAG Workflow

The application implements Retrieval-Augmented Generation.

1. **Document loading:** Extract text from PDF and TXT files.
2. **Text splitting:** Divide content into chunks using RecursiveCharacterTextSplitter.
3. **Embedding generation:** Convert chunks into vector representations using Hugging Face.
4. **Vector storage:** Store embeddings in FAISS.
5. **Similarity search:** Retrieve the most relevant chunks for a question.
6. **Prompt construction:** Add retrieved context to a LangChain prompt.
7. **Answer generation:** Use Google Gemini to generate an answer based on the retrieved context.
8. **Source display:** Return the answer with document source metadata.

## 9. Testing

Run the API tests:

```bash
python -m pytest tests/test_api.py -v
```

The tests cover:
- Health endpoint.
- Successful TXT upload.
- Unsupported file upload.
- Empty file upload.
- Successful chat response.
- Empty question validation.
- Chat request without an indexed document.

Some API tests use mocked service functions to avoid external API calls.

## 10. Limitations and Future Improvements

Current limitations:
- PDF and TXT files are supported.
- FAISS uses a local vector index.
- The vector index is shared across uploaded documents.
- There is no user authentication or document-level access control.
- The application is designed as a local demonstration.

Future improvements:
- Add user authentication.
- Support DOCX and additional document formats.
- Add document deletion and index management.
- Support separate indexes for individual users.
- Improve retrieval using hybrid search and reranking.
- Add conversation memory.
- Deploy the application to a cloud platform.
- Add more comprehensive automated and integration tests.

## 11. Security Considerations

- Store API keys in environment variables.
- Keep `.env` out of version control.
- Validate uploaded file extensions and sizes.
- Use trusted local FAISS index files only because loading the index metadata uses Python deserialization.
- Add authentication, authorization, and stronger upload controls before production deployment.

## 12. Conclusion

The Intelligent Document Assistant demonstrates an end-to-end AI application integrating a REST API, web interface, document processing, vector search, and LLM-based answer generation.

It provides practical experience with FastAPI, Streamlit, LangChain, RAG, embeddings, FAISS, and Google Gemini.