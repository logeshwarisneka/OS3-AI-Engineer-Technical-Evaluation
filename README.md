# OS3 AI Engineer Technical Evaluation

This repository contains my three completed projects for the OS3 AI Engineer Technical Evaluation.

I selected and implemented one assignment from each level, focusing on LangChain, Retrieval-Augmented Generation (RAG), and end-to-end AI application development.

## Projects

### L1 – LangChain-Based Chatbot

**Folder:** `set1_langchain_chatbot/`

A conversational AI chatbot built using LangChain and Google Gemini.

Key features:
- Conversational question-answering.
- Prompt templates.
- Conversation history management.
- Session-based conversations.

### L2 – RAG Chatbot

**Folder:** `set2_rag_chatbot/`

A Retrieval-Augmented Generation chatbot that answers questions using uploaded documents.

Key features:
- PDF and TXT document processing.
- Text chunking.
- Hugging Face embeddings.
- FAISS vector storage.
- Similarity-based document retrieval.
- Context-based answers using Google Gemini.

### L3 – End-to-End AI Application

**Project:** Intelligent Document Assistant

**Folder:** `set3_end_to_end_ai_app/`

An end-to-end AI application that allows users to upload documents and ask questions through a web interface.

Key features:
- FastAPI REST API backend.
- Streamlit frontend.
- Document upload and processing.
- LangChain-based RAG workflow.
- Hugging Face embeddings.
- FAISS vector database.
- Google Gemini answer generation.
- Source information in responses.
- Automated API tests.

## Technology Stack

- Python
- LangChain
- Google Gemini
- Hugging Face
- FAISS
- FastAPI
- Streamlit
- REST APIs
- Pytest
- Git and GitHub

## Repository Structure

```text
OS3_AI_ENGINEER_EVALUATION/
├── set1_langchain_chatbot/
├── set2_rag_chatbot/
├── set3_end_to_end_ai_app/
└── README.md
```

## Setup

Each project has its own README with setup instructions, dependencies, configuration, and execution commands.

A valid Google Gemini API key is required for the LLM functionality. Configure it using the `.env` instructions in the respective project README.

## Note

This repository was created as part of the OS3 AI Engineer Technical Evaluation.

All three selected projects have been implemented and tested.