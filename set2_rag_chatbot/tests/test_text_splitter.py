
import pytest

from langchain_core.documents import Document
from app.text_splitter import split_documents


def test_split_large_document():
    document = Document(
        page_content="This is a sample sentence. " * 100,
        metadata={"source": "sample.txt"}
    )

    chunks = split_documents(
        [document],
        chunk_size=200,
        chunk_overlap=40
    )

    assert len(chunks) > 1


def test_preserve_metadata():
    document = Document(
        page_content="Company policy information. " * 20,
        metadata={"source": "policy.txt"}
    )

    chunks = split_documents([document])

    assert all(
        chunk.metadata["source"] == "policy.txt"
        for chunk in chunks
    )


def test_empty_documents():
    with pytest.raises(ValueError):
        split_documents([])


def test_invalid_chunk_size():
    document = Document(
        page_content="Sample content."
    )

    with pytest.raises(ValueError):
        split_documents(
            [document],
            chunk_size=0
        )


def test_invalid_overlap():
    document = Document(
        page_content="Sample content."
    )

    with pytest.raises(ValueError):
        split_documents(
            [document],
            chunk_size=100,
            chunk_overlap=100
        )
