
from app.document_loader import load_documents_from_folder
from app.text_splitter import split_documents


# Step 1: Load documents
documents = load_documents_from_folder("documents")

print("Original documents:", len(documents))


# Step 2: Split documents into chunks
chunks = split_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100
)

print("Total chunks generated:", len(chunks))


# Step 3: Display sample chunks
for index, chunk in enumerate(chunks[:5], start=1):

    print(f"\n----- CHUNK {index} -----")

    print("Metadata:", chunk.metadata)

    print("Content:")
    print(chunk.page_content)
