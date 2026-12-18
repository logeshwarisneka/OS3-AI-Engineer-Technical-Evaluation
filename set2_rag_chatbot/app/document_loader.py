
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


SUPPORTED_EXTENSIONS = {".pdf", ".txt"}


def load_document(file_path: str):
    """
    Load a PDF or TXT document and return
    its content as LangChain Document objects.
    """

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    # Check whether the file is actually a file
    if not path.is_file():
        raise ValueError(
            "The provided path is not a file."
        )

    # Validate file extension
    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            "Unsupported file format. "
            "Only PDF and TXT files are supported."
        )

    # Load PDF
    if extension == ".pdf":
        loader = PyPDFLoader(str(path))

    # Load TXT
    else:
        loader = TextLoader(
            str(path),
            encoding="utf-8"
        )

    documents = loader.load()

    # Validate extracted content
    documents = [
        doc for doc in documents
        if doc.page_content.strip()
    ]

    if not documents:
        raise ValueError(
            "No readable text found in the document."
        )

    return documents


def load_documents_from_folder(folder_path: str):
    """
    Load all supported PDF and TXT files
    from a specified folder.
    """

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder_path}"
        )

    if not folder.is_dir():
        raise ValueError(
            "The provided path is not a directory."
        )

    all_documents = []

    for file_path in folder.iterdir():

        if (
            file_path.is_file()
            and file_path.suffix.lower()
            in SUPPORTED_EXTENSIONS
        ):
            try:
                documents = load_document(
                    str(file_path)
                )

                all_documents.extend(documents)

                print(
                    f"Loaded: {file_path.name}"
                )

            except Exception as error:
                print(
                    f"Could not load {file_path.name}: "
                    f"{error}"
                )

    if not all_documents:
        raise ValueError(
            "No readable PDF or TXT documents found."
        )

    return all_documents
