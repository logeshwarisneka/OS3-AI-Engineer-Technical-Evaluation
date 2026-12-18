
from app.document_loader import load_documents_from_folder
from app.text_splitter import split_documents

from app.vector_store import (
    get_embeddings,
    create_vector_store,
    save_vector_store
)


def main():

    # Step 1: Load documents
    print("Loading documents...")

    documents = load_documents_from_folder(
        "documents"
    )

    print("Documents loaded:", len(documents))


    # Step 2: Split documents
    print("\nSplitting documents...")

    chunks = split_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    print("Chunks generated:", len(chunks))


    # Step 3: Initialize embedding model
    print("\nLoading embedding model...")

    embeddings = get_embeddings()

    print("Embedding model initialized!")


    # Step 4: Create FAISS vector store
    print("\nCreating FAISS vector store...")

    vector_store = create_vector_store(
        chunks,
        embeddings
    )

    print("FAISS vector store created!")


    # Step 5: Save vector store
    print("\nSaving vector store...")

    save_vector_store(
        vector_store,
        "vector_db"
    )

    print("Vector store saved successfully!")


if __name__ == "__main__":
    main()
