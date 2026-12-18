from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.core.config import (
    EMBEDDING_MODEL_NAME,
    VECTOR_DB_PATH
)


SUPPORTED_EXTENSIONS = {".pdf", ".txt"}


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def process_document(file_path: str):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError("Uploaded document was not found.")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError("Only PDF and TXT files are supported.")

    if path.suffix.lower() == ".pdf":
        loader = PyPDFLoader(str(path))
    else:
        loader = TextLoader(str(path), encoding="utf-8")

    documents = loader.load()

    documents = [
        document for document in documents
        if document.page_content.strip()
    ]

    if not documents:
        raise ValueError("No readable text found in the document.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        raise ValueError("Document splitting produced no chunks.")

    embeddings = get_embeddings()

    index_file = VECTOR_DB_PATH / "index.faiss"
    metadata_file = VECTOR_DB_PATH / "index.pkl"

    if index_file.exists() and metadata_file.exists():
        vector_store = FAISS.load_local(
            str(VECTOR_DB_PATH),
            embeddings,
            allow_dangerous_deserialization=True
        )

        vector_store.add_documents(chunks)

    else:
        vector_store = FAISS.from_documents(
            chunks,
            embeddings
        )

    vector_store.save_local(str(VECTOR_DB_PATH))

    return len(chunks)