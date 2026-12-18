
from app.vector_store import (
    get_embeddings,
    load_vector_store,
    search_documents
)


def main():

    # Step 1: Load the embedding model
    print("Loading embedding model...")

    embeddings = get_embeddings()


    # Step 2: Load saved FAISS index
    print("\nLoading FAISS database...")

    vector_store = load_vector_store(
        "vector_db",
        embeddings
    )

    print("FAISS database loaded!")


    # Step 3: Ask a question
    query = "How many annual leave days are provided?"

    print("\nUser Query:", query)


    # Step 4: Retrieve relevant chunks
    results = search_documents(
        vector_store,
        query,
        k=3
    )


    # Step 5: Display results
    print("\nRetrieved Documents:")

    for index, document in enumerate(
        results,
        start=1
    ):

        print(f"\nResult {index}")

        print("Source:", document.metadata)

        print("Content:", document.page_content)


if __name__ == "__main__":
    main()
