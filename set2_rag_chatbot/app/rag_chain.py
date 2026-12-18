
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import (
    GOOGLE_API_KEY,
    MODEL_NAME,
    TEMPERATURE,
    TOP_K,
    VECTOR_DB_PATH,
    validate_config
)

from app.prompts import rag_prompt

from app.vector_store import (
    get_embeddings,
    load_vector_store,
    search_documents
)


class RAGChatbot:

    def __init__(self):

        validate_config()

        # Initialize Gemini
        self.llm = ChatGoogleGenerativeAI(
            model=MODEL_NAME,
            google_api_key=GOOGLE_API_KEY,
            temperature=TEMPERATURE
        )

        # Initialize embeddings
        self.embeddings = get_embeddings()

        # Load FAISS database
        self.vector_store = load_vector_store(
            path=VECTOR_DB_PATH,
            embeddings=self.embeddings
        )

        # Create prompt and model chain
        self.chain = rag_prompt | self.llm


    def retrieve_context(self, question, k=TOP_K):

        if not question or not question.strip():
            raise ValueError(
                "Question cannot be empty."
            )

        documents = search_documents(
            self.vector_store,
            question,
            k=k
        )

        return documents


    def format_context(self, documents):

        context_parts = []

        for index, document in enumerate(
            documents,
            start=1
        ):

            source = document.metadata.get(
                "source",
                "Unknown source"
            )

            page = document.metadata.get("page")

            if page is not None:
                source_info = (
                    f"{source}, page {page + 1}"
                )
            else:
                source_info = source

            context_parts.append(
                f"[Source {index}: {source_info}]\n"
                f"{document.page_content}"
            )

        return "\n\n".join(context_parts)


    def ask(self, question, k=TOP_K):

        # Step 1: Retrieve relevant chunks
        documents = self.retrieve_context(
            question,
            k
        )

        if not documents:
            return {
                "answer": (
                    "I could not find this information "
                    "in the uploaded documents."
                ),
                "sources": []
            }

        # Step 2: Format retrieved context
        context = self.format_context(documents)

        # Step 3: Generate answer using Gemini
        response = self.chain.invoke({
            "context": context,
            "question": question
        })

        # Step 4: Collect source information
        sources = []

        for document in documents:

            source = {
                "source": document.metadata.get(
                    "source",
                    "Unknown"
                ),
                "page": document.metadata.get("page"),
                "content": document.page_content
            }

            sources.append(source)

        return {
            "answer": response.content,
            "sources": sources
        }
