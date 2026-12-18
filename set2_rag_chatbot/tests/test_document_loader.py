
from pathlib import Path

import pytest

from app.document_loader import load_document


def test_load_txt_document(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "This is a sample document.",
        encoding="utf-8"
    )

    documents = load_document(str(file_path))

    assert len(documents) == 1
    assert "sample document" in documents[0].page_content


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_document("missing.txt")


def test_unsupported_file(tmp_path):
    file_path = tmp_path / "sample.docx"
    file_path.write_text("Sample", encoding="utf-8")

    with pytest.raises(ValueError):
        load_document(str(file_path))


def test_empty_txt_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_document(str(file_path))
