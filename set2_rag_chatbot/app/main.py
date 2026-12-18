
from app.rag_chain import RAGChatbot


def main():

    print("=" * 55)
    print("       DOCUMENT INTELLIGENCE - RAG CHATBOT")
    print("=" * 55)

    try:
        chatbot = RAGChatbot()

        print("\nRAG chatbot initialized successfully!")
        print("Ask questions about your uploaded documents.")
        print("Type 'exit' to quit.\n")

    except Exception as error:
        print("\nFailed to initialize chatbot.")
        print("Check your API key, embedding model,")
        print("and saved FAISS database.")
        print("Technical details:", error)
        return

    while True:

        try:
            question = input("\nYou: ").strip()

            if question.lower() == "exit":
                print("\nGoodbye!")
                break

            if not question:
                print("Please enter a question.")
                continue

            result = chatbot.ask(question)

            print("\nAssistant:")
            print(result["answer"])

            print("\nSources:")

            for source in result["sources"]:
                print("-", source["source"])

                if source["page"] is not None:
                    print(
                        "  Page:",
                        source["page"] + 1
                    )

        except KeyboardInterrupt:
            print("\n\nChatbot stopped.")
            break

        except Exception as error:
            print("\nUnable to process your question.")
            print("Technical details:", error)


if __name__ == "__main__":
    main()
