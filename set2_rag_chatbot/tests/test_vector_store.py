
import hashlib

import pytest

from langchain_core.embeddings import Embeddings
from langchain_core.documents import Document

from app.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store,
    search_documents
)


class FakeEmbeddings(Embeddings):
    """
    Lightweight deterministic embeddings for testing.
    """

    def _embed(self, text):

        vector = [0.0] * 16

        tokens = text.lower().split()

        for token in tokens:

            digest = hashlib.sha256(
                token.encode("utf-8")
            ).digest()

            index = int.from_bytes(
                digest[:2],
                "big"
            ) % 16

            vector[index] += 1.0

        return vector

    def embed_documents(self, texts):
        return [
            self._embed(text)
            for text in texts
        ]

    def embed_query(self, text):
        return self._embed(text)


@pytest.fixture
def sample_documents():

    return [
        Document(
            page_content=(
                "Employees receive 18 days "
                "of annual leave."
            ),
            metadata={"source": "policy.txt"}
        ),

        Document(
            page_content=(
                "The company develops Python "
                "and artificial intelligence software."
            ),
            metadata={"source": "overview.txt"}
        ),

        Document(
            page_content=(
                "Employees can request sick leave "
                "when they are unwell."
            ),
            metadata={"source": "policy.txt"}
        )
    ]


@pytest.fixture
def fake_embeddings():
    return FakeEmbeddings()


def test_create_vector_store(
    sample_documents,
    fake_embeddings
):

    vector_store = create_vector_store(
        sample_documents,
        fake_embeddings
    )

    assert vector_store is not None
    assert vector_store.index.ntotal == 3


def test_empty_documents(fake_embeddings):

    with pytest.raises(ValueError):
        create_vector_store(
            [],
            fake_embeddings
        )


def test_save_and_load_vector_store(
    sample_documents,
    fake_embeddings,
    tmp_path
):

    vector_store = create_vector_store(
        sample_documents,
        fake_embeddings
    )

    save_path = tmp_path / "test_vector_db"

    save_vector_store(
        vector_store,
        str(save_path)
    )

    loaded_store = load_vector_store(
        str(save_path),
        fake_embeddings
    )

    assert loaded_store.index.ntotal == 3


def test_search_documents(
    sample_documents,
    fake_embeddings
):

    vector_store = create_vector_store(
        sample_documents,
        fake_embeddings
    )

    results = search_documents(
        vector_store,
        "annual leave",
        k=2
    )

    assert len(results) == 2

    assert all(
        isinstance(doc, Document)
        for doc in results
    )


def test_empty_query(
    sample_documents,
    fake_embeddings
):

    vector_store = create_vector_store(
        sample_documents,
        fake_embeddings
    )

    with pytest.raises(ValueError):
        search_documents(
            vector_store,
            ""
        )


def test_invalid_k(
    sample_documents,
    fake_embeddings
):

    vector_store = create_vector_store(
        sample_documents,
        fake_embeddings
    )

    with pytest.raises(ValueError):
        search_documents(
            vector_store,
            "annual leave",
            k=0
        )


def test_missing_vector_store(
    tmp_path,
    fake_embeddings
):

    with pytest.raises(FileNotFoundError):
        load_vector_store(
            str(tmp_path / "missing_db"),
            fake_embeddings
        )
