
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


load_dotenv()

EMBEDDING_MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL_NAME",
    "sentence-transformers/all-MiniLM-L6-v2"
)

VECTOR_DB_PATH = os.getenv(
    "VECTOR_DB_PATH",
    "vector_db"
)

TOP_K = int(os.getenv("TOP_K", "3"))


def get_embeddings():
    """
    Initialize the Hugging Face embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


def create_vector_store(chunks, embeddings=None):
    """
    Convert document chunks into embeddings
    and create a FAISS vector store.
    """

    if not chunks:
        raise ValueError(
            "No document chunks provided."
        )

    if embeddings is None:
        embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


def save_vector_store(
    vector_store,
    path=VECTOR_DB_PATH
):
    """
    Save the FAISS index to local storage.
    """

    if vector_store is None:
        raise ValueError(
            "Vector store cannot be empty."
        )

    Path(path).mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(str(path))

    return str(path)


def load_vector_store(
    path=VECTOR_DB_PATH,
    embeddings=None
):
    """
    Load a previously saved FAISS index.
    """

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Vector database not found: {path}"
        )

    index_file = path / "index.faiss"
    metadata_file = path / "index.pkl"

    if not index_file.exists() or not metadata_file.exists():
        raise FileNotFoundError(
            "FAISS index files are missing."
        )

    if embeddings is None:
        embeddings = get_embeddings()

    vector_store = FAISS.load_local(
        str(path),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def search_documents(
    vector_store,
    query,
    k=TOP_K
):
    """
    Retrieve the most relevant document chunks.
    """

    if vector_store is None:
        raise ValueError(
            "Vector store is not initialized."
        )

    if not query or not query.strip():
        raise ValueError(
            "Search query cannot be empty."
        )

    if k <= 0:
        raise ValueError(
            "Number of results must be greater than zero."
        )

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results
