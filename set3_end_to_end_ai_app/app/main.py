from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(
    title="Intelligent Document Assistant API",
    description=(
        "A RAG-based document question-answering application "
        "using LangChain, Gemini, Hugging Face and FAISS."
    ),
    version="1.0.0"
)

app.include_router(router)