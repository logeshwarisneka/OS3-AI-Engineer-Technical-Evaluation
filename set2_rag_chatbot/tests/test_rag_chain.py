
import pytest

from langchain_core.documents import Document

from app.rag_chain import RAGChatbot


class FakeVectorStore:
    """Simulates FAISS retrieval for unit testing."""

    def __init__(self, documents):
        self.documents = documents

    def similarity_search(self, query, k=3):
        return self.documents[:k]


class FakeResponse:
    content = "Employees receive 18 days of annual leave."


class FakeChain:
    """Simulates the Gemini response."""

    def __init__(self):
        self.last_input = None

    def invoke(self, inputs):
        self.last_input = inputs
        return FakeResponse()


@pytest.fixture
def sample_documents():

    return [
        Document(
            page_content=(
                "Employees receive 18 days "
                "of annual leave."
            ),
            metadata={
                "source": "company_policy.txt"
            }
        ),

        Document(
            page_content=(
                "Employees can request sick leave."
            ),
            metadata={
                "source": "company_policy.txt"
            }
        )
    ]


@pytest.fixture
def chatbot(sample_documents):

    # Bypass __init__ to avoid real API/model initialization.
    bot = RAGChatbot.__new__(RAGChatbot)

    bot.vector_store = FakeVectorStore(
        sample_documents
    )

    bot.chain = FakeChain()

    return bot


def test_retrieve_context(chatbot):

    results = chatbot.retrieve_context(
        "How many annual leave days?"
    )

    assert len(results) == 2
    assert "18 days" in results[0].page_content


def test_retrieve_context_rejects_empty_question(chatbot):

    with pytest.raises(ValueError):
        chatbot.retrieve_context("")


def test_format_context(chatbot, sample_documents):

    context = chatbot.format_context(
        sample_documents
    )

    assert "company_policy.txt" in context
    assert "18 days" in context
    assert "sick leave" in context


def test_ask_returns_answer_and_sources(chatbot):

    result = chatbot.ask(
        "How many annual leave days?"
    )

    assert result["answer"] == (
        "Employees receive 18 days of annual leave."
    )

    assert len(result["sources"]) == 2

    assert (
        result["sources"][0]["source"]
        == "company_policy.txt"
    )


def test_ask_passes_context_to_generation(chatbot):

    chatbot.ask(
        "How many annual leave days?"
    )

    inputs = chatbot.chain.last_input

    assert "18 days" in inputs["context"]

    assert (
        inputs["question"]
        == "How many annual leave days?"
    )


def test_ask_rejects_empty_question(chatbot):

    with pytest.raises(ValueError):
        chatbot.ask("")
