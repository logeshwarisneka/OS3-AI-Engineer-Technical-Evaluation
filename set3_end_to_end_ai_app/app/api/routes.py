from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.api.schemas import (
    ChatRequest,
    ChatResponse,
    UploadResponse,
    HealthResponse
)

from app.services.document_service import process_document
from app.services.chat_service import ask_question

from app.core.config import DOCUMENTS_DIR


router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    return {
        "status": "healthy",
        "application": "Intelligent Document Assistant"
    }


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):

    original_name = Path(file.filename or "").name
    extension = Path(original_name).suffix.lower()

    if extension not in {".pdf", ".txt"}:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    if not original_name:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    unique_name = f"{uuid4().hex}{extension}"
    file_path = DOCUMENTS_DIR / unique_name

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        # Basic upload size limit: 10 MB
        if len(content) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File size must not exceed 10 MB."
            )

        file_path.write_bytes(content)

        chunks_created = process_document(str(file_path))

        return {
            "filename": original_name,
            "message": "Document uploaded and indexed successfully.",
            "chunks_created": chunks_created
        }

    except HTTPException:
        raise

    except Exception as error:
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        result = ask_question(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(error)}"
        )