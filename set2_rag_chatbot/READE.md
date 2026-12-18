# L2-01: Retrieval-Augmented Generation (RAG) Chatbot

## 1. Project Overview

This project implements a Retrieval-Augmented Generation (RAG) chatbot using LangChain, Google Gemini, Hugging Face embeddings, and FAISS.

The application allows users to ask questions about uploaded PDF and TXT documents. It extracts document content, splits the text into smaller chunks, converts the chunks into embeddings, and stores them in a FAISS vector database.

When a user asks a question, the system retrieves relevant document chunks and provides them as context to Google Gemini to generate an answer.

The chatbot also provides source information to help users identify where the retrieved information came from.

## 2. Objectives

- Build a document-based question-answering chatbot.
- Support PDF and TXT document ingestion.
- Extract and split document text into manageable chunks.
- Generate embeddings using Hugging Face.
- Store and search embeddings using FAISS.
- Integrate Google Gemini for answer generation.
- Retrieve relevant context before generating responses.
- Provide source information with answers.
- Handle questions that cannot be answered from the uploaded documents.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | RAG pipeline orchestration |
| Google Gemini | Natural language answer generation |
| Hugging Face | Text embedding generation |
| Sentence Transformers | Embedding model |
| FAISS | Vector storage and similarity search |
| PyPDF | PDF document extraction |
| python-dotenv | Environment configuration |
| pytest | Automated testing |

### Embedding Model

Model: `sentence-transformers/all-MiniLM-L6-v2`

This model converts document chunks and user questions into numerical vector representations for semantic similarity search.

### Language Model

Google Gemini is used to generate answers using the context retrieved from FAISS.

## 4. Project Structure

```text
set2_rag_chatbot/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── prompts.py
│   ├── rag_chain.py
│   └── main.py
│
├── documents/
│   ├── company_policy.txt
│   └── company_overview.txt
│
├── vector_db/
│   ├── index.faiss
│   └── index.pkl
│
├── tests/
│   ├── test_document_loader.py
│   ├── test_text_splitter.py
│   ├── test_vector_store.py
│   └── test_rag_chain.py
│
├── rebuild_index.py
├── evaluate_retrieval.py
├── test_vector_creation.py
├── test_vector_search.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. System Architecture

The application follows a modular RAG architecture.

```text
             PDF / TXT Documents
                     |
                     v
              Document Loader
                     |
                     v
               Text Extraction
                     |
                     v
               Text Splitter
                     |
                     v
              Document Chunks
                     |
                     v
           Hugging Face Embeddings
                     |
                     v
               FAISS Index
                     |
                     v
              Vector Storage
                     |
                     |
              User Question
                     |
                     v
            Query Embedding
                     |
                     v
             FAISS Retrieval
                     |
                     v
          Relevant Document Chunks
                     |
                     v
              Context Formatting
                     |
                     v
               RAG Prompt
                     |
                     v
              Google Gemini
                     |
                     v
             Generated Answer
                     |
                     v
           Answer + Source Details
```

## 6. Core Modules

### 6.1 Document Loader

File: `app/document_loader.py`

Responsibilities:
- Load PDF documents using PyPDFLoader.
- Load TXT documents using TextLoader.
- Validate file existence and file formats.
- Extract document text.
- Preserve document metadata.
- Support loading multiple documents from a folder.

### 6.2 Text Splitter

File: `app/text_splitter.py`

Uses LangChain's `RecursiveCharacterTextSplitter`.

Initial configuration:

| Parameter | Value |
|---|---:|
| Chunk size | 500 |
| Chunk overlap | 100 |
| Length function | Character count |

The overlap helps preserve context between consecutive chunks.

### 6.3 Embedding Generation and FAISS

File: `app/vector_store.py`

Responsibilities:
- Initialize the Hugging Face embedding model.
- Convert document chunks into vectors.
- Create the FAISS vector index.
- Save and reload the vector database.
- Retrieve relevant document chunks using similarity search.

The vector database is stored locally in the `vector_db/` directory.

### 6.4 RAG Prompt

File: `app/prompts.py`

Defines instructions for grounded document question answering.

The prompt instructs the model to:
- Use retrieved context to answer questions.
- Avoid inventing information.
- Provide clear and concise responses.
- Acknowledge when information is unavailable in the uploaded documents.

### 6.5 RAG Chain

File: `app/rag_chain.py`

Responsibilities:
- Initialize Google Gemini.
- Load the Hugging Face embedding model.
- Load the saved FAISS index.
- Retrieve relevant document chunks.
- Format the retrieved context.
- Pass the question and context to Gemini.
- Return generated answers and source information.

### 6.6 Main Application

File: `app/main.py`

Provides a command-line interface for interacting with the RAG chatbot.

Users can ask questions, view answers and source filenames, and exit the application.

## 7. Retrieval Strategy

The application uses semantic similarity search through FAISS.

The retrieval process:

1. Convert the user's question into an embedding.
2. Compare the query vector with stored document vectors.
3. Retrieve the most similar document chunks.
4. Select the top three chunks by default.
5. Pass the retrieved chunks to Google Gemini as context.

### Retrieval Configuration

| Setting | Value |
|---|---|
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | FAISS |
| Search method | Similarity search |
| Default top-k | 3 |
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |

The top-k value can be adjusted through the environment configuration.

## 8. Installation and Setup

### Prerequisites

- Python 3.9 or later.
- Google Gemini API key.
- Internet connection for model access and initial embedding-model download.

### Step 1: Navigate to the project

```bash
cd set2_rag_chatbot
```

### Step 2: Activate the virtual environment

If using the shared parent virtual environment on Windows PowerShell:

```powershell
..\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Get a Gemini API key from:

https://aistudio.google.com/apikey

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
MODEL_NAME=gemini-3.5-flash-lite
TEMPERATURE=0.2

EMBEDDING_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
VECTOR_DB_PATH=vector_db
TOP_K=3
```

Replace the API key placeholder with your actual key.

Do not commit `.env` to GitHub.

### Step 5: Add documents

Place PDF or TXT files inside:

```text
documents/
```

Sample documents included in this project:

- company_policy.txt
- company_overview.txt

### Step 6: Build the FAISS database

```bash
python rebuild_index.py
```

This loads the documents, generates chunks and embeddings, creates the FAISS index, and saves the vector database.

### Step 7: Run the chatbot

```bash
python -m app.main
```

## 9. Sample Questions and Expected Outputs

The following examples use the included sample documents.

### Example 1: Annual Leave

**Question:**

How many annual leave days are provided?

**Expected answer:**

Employees are entitled to 18 days of annual leave per calendar year.

**Source:** `company_policy.txt`

### Example 2: Leave Approval

**Question:**

Who approves leave requests?

**Expected answer:**

Employees must submit leave requests to their reporting manager for approval.

**Source:** `company_policy.txt`

### Example 3: Company Technologies

**Question:**

Which technologies does the company work with?

**Expected answer:**

The company works with Python development, machine learning, cloud computing, and automation.

**Source:** `company_overview.txt`

### Example 4: Unsupported Information

**Question:**

What is the salary of the company's CEO?

**Expected answer:**

I could not find this information in the uploaded documents.

This demonstrates the chatbot's context-grounded answering behavior.

*These are expected example responses; actual demonstration outputs should be recorded separately.*

## 10. Testing

The project uses pytest for automated testing.

### Test Modules

| Test file | Test coverage |
|---|---|
| `test_document_loader.py` | Document loading and validation |
| `test_text_splitter.py` | Chunk generation and metadata preservation |
| `test_vector_store.py` | FAISS creation, persistence, and retrieval |
| `test_rag_chain.py` | Context retrieval, formatting, and generation workflow |

### Run all tests

```bash
python -m pytest tests/ -v
```

The project currently contains 22 test cases across the four test modules.

The vector-store and RAG-chain unit tests use lightweight fake components where appropriate to avoid unnecessary external model calls.

Live integration testing is performed separately using the actual embedding model, FAISS index, and Gemini API.

## 11. Retrieval Evaluation

The project includes `evaluate_retrieval.py`.

It evaluates whether the expected source document appears in the top three retrieved results for a set of predefined questions.

Run:

```bash
python evaluate_retrieval.py
```

The evaluation reports:
- Test questions.
- Expected source filenames.
- Retrieved source filenames.
- Retrieval pass/fail results.
- FAISS distance scores.

This provides a basic method for checking whether the retrieval system finds the expected document sources.

## 12. Error Handling

The application handles:
- Missing document files.
- Unsupported document formats.
- Empty document content.
- Invalid chunking parameters.
- Missing FAISS indexes.
- Empty user questions.
- Missing API configuration.
- Model or API failures.

## 13. Design Decisions

- **LangChain:** Used to organize document loading, text splitting, prompts, and model interaction.
- **Hugging Face:** Used for local embedding generation.
- **FAISS:** Selected for efficient local vector similarity search.
- **Google Gemini:** Used for generating natural-language answers from retrieved context.
- **Modular architecture:** Separates ingestion, splitting, storage, retrieval, and generation.
- **Source metadata:** Preserved to help identify the origin of retrieved information.
- **Environment configuration:** Keeps API credentials outside the application source code.

## 14. Limitations

- The application currently provides a command-line interface.
- Scanned PDFs without extractable text require OCR support.
- Retrieval quality depends on document quality, chunk size, overlap, and embedding performance.
- The FAISS database must be rebuilt when source documents or embedding configurations change.
- The system uses a local vector index and does not currently provide multi-user database management.
- Gemini requires an internet connection and a valid API key.
- Retrieval does not guarantee that every generated answer is correct; outputs should be validated against source documents.

## 15. Future Enhancements

- Add a Streamlit interface for document uploads and chat.
- Support multiple document formats.
- Add OCR for scanned PDF files.
- Implement persistent conversation history.
- Add hybrid keyword and semantic retrieval.
- Introduce reranking to improve retrieval relevance.
- Add document-level filtering and source citations.
- Evaluate retrieval using a larger question-and-answer dataset.

## 16. Conclusion

The project implements a complete Retrieval-Augmented Generation chatbot using LangChain, Hugging Face embeddings, FAISS, and Google Gemini.

It demonstrates document ingestion, text chunking, embedding generation, vector database integration, semantic retrieval, prompt engineering, and context-grounded answer generation.

The system enables users to ask questions about their own documents and receive relevant responses with source information.

**Assignment:** L2-01 – RAG Chatbot

**Status:** Completed after successful implementation and testing.