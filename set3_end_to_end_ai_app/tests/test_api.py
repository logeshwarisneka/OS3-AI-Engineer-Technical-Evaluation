
from fastapi.testclient import TestClient
from app.main import app
import app.api.routes as routes

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_upload_txt_success(monkeypatch):
    def mock_process_document(file_path):
        return 5

    monkeypatch.setattr(
        routes,
        "process_document",
        mock_process_document
    )

    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.txt",
                b"This is a sample document for testing.",
                "text/plain"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["chunks_created"] == 5
    assert response.json()["filename"] == "sample.txt"


def test_upload_unsupported_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.jpg",
                b"fake image content",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 400


def test_upload_empty_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "empty.txt",
                b"",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_chat_success(monkeypatch):
    def mock_ask_question(question):
        return {
            "answer": "The document contains sample information.",
            "sources": [
                {
                    "source": "sample.txt",
                    "page": None
                }
            ]
        }

    monkeypatch.setattr(
        routes,
        "ask_question",
        mock_ask_question
    )

    response = client.post(
        "/chat",
        json={
            "question": "What does the document contain?"
        }
    )

    assert response.status_code == 200
    assert "sample information" in response.json()["answer"]
    assert len(response.json()["sources"]) == 1


def test_chat_empty_question():
    response = client.post(
        "/chat",
        json={"question": ""}
    )

    assert response.status_code == 422


def test_chat_without_index(monkeypatch):
    def mock_ask_question(question):
        raise FileNotFoundError(
            "No documents have been indexed. Upload a document first."
        )

    monkeypatch.setattr(
        routes,
        "ask_question",
        mock_ask_question
    )

    response = client.post(
        "/chat",
        json={"question": "Explain the document."}
    )

    assert response.status_code == 404
