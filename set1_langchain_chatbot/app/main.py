from uuid import uuid4

from app.chatbot import ChatBot


def main():

    print("=" * 55)
    print("       LANGCHAIN CONVERSATIONAL AI CHATBOT")
    print("=" * 55)

    try:
        chatbot = ChatBot()

    except Exception as error:
        print(f"\nUnable to initialize chatbot: {error}")
        return

    session_id = str(uuid4())

    print("\nChatbot initialized successfully!")
    print("Type 'exit' to quit.")
    print("Type 'new' to start a new conversation.")
    print("-" * 55)

    while True:

        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() == "exit":
                print("\nChatbot: Goodbye!")
                break

            if user_input.lower() == "new":
                session_id = str(uuid4())
                print("\nChatbot: Started a new conversation!")
                continue

            if not user_input:
                print("Chatbot: Please enter a message.")
                continue

            response = chatbot.get_response(
                user_input,
                session_id
            )

            print(f"\nChatbot: {response}")

        except KeyboardInterrupt:
            print("\n\nChatbot: Goodbye!")
            break

        except Exception as error:
            print("\nChatbot: Sorry, I couldn't process your request.")
            print(f"Technical details: {error}")
            
            


if __name__ == "__main__":
    main()