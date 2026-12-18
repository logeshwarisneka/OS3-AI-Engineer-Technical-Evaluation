from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.chat_history import (
    InMemoryChatMessageHistory
)

from langchain_core.runnables.history import (
    RunnableWithMessageHistory
)

from app.config import (
    GOOGLE_API_KEY,
    MODEL_NAME,
    TEMPERATURE,
    validate_config
)

from app.prompts import chat_prompt


# Store conversation history for each session
store = {}


def get_session_history(session_id: str):

    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


class ChatBot:

    def __init__(self):

        validate_config()

        # Initialize Gemini
        self.llm = ChatGoogleGenerativeAI(
            model=MODEL_NAME,
            google_api_key=GOOGLE_API_KEY,
            temperature=TEMPERATURE
        )

        # Create LangChain chain
        self.chain = chat_prompt | self.llm

        # Add conversation memory
        self.chat_with_history = RunnableWithMessageHistory(
            self.chain,
            get_session_history,
            input_messages_key="input",
            history_messages_key="history"
        )

    def get_response(self, message, session_id):

        if not message.strip():
            raise ValueError("Message cannot be empty.")

        response = self.chat_with_history.invoke(
            {"input": message},
            config={
                "configurable": {
                    "session_id": session_id
                }
            }
        )

        return response.content