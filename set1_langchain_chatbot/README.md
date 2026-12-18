# L1-01: LangChain-Based Chatbot

## 1. Project Overview

This project implements a conversational AI chatbot using **LangChain** and **Google Gemini**. It allows users to interact with an AI assistant through a command-line interface.

The chatbot maintains conversation history within each session, allowing it to understand previous messages and provide context-aware responses. Users can also start a new conversation to reset the chat history.

## 2. Objectives

- Build a conversational chatbot using LangChain.
- Integrate Google Gemini as the Large Language Model (LLM).
- Create reusable prompt templates.
- Maintain conversation history across multiple interactions.
- Support separate conversation sessions.
- Organize the application using a modular Python structure.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | LLM integration and conversation workflow |
| Google Gemini | Generates AI responses |
| langchain-google-genai | Connects LangChain with Gemini |
| python-dotenv | Manages environment variables |
| pytest | Tests application functionality |

## 4. Project Structure

```text
set1_langchain_chatbot/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── prompts.py
│   ├── chatbot.py
│   └── main.py
│
├── tests/
│   └── test_chatbot.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### File Description

- `config.py` – Loads environment variables and validates the Gemini API configuration.
- `prompts.py` – Defines the system instructions and reusable chat prompt template.
- `chatbot.py` – Initializes the Gemini model, creates the LangChain chain, and manages conversation history.
- `main.py` – Provides the command-line interface for interacting with the chatbot.
- `test_chatbot.py` – Contains tests for session history creation, reuse, and session separation.
- `.env` – Stores the Google Gemini API key and model configuration.
- `.env.example` – Provides an example of the required environment variables.
- `requirements.txt` – Lists the Python dependencies.
- `.gitignore` – Prevents sensitive files and unnecessary files from being committed.

## 5. Architecture and Workflow

The application follows a modular architecture.

```text
          User Input
              |
              v
          main.py
              |
              v
          chatbot.py
              |
              v
       Chat Prompt Template
           (prompts.py)
              |
              v
       Conversation History
              |
              v
       Google Gemini Model
              |
              v
         AI Response
              |
              v
        Display to User
```

### Workflow Explanation

1. The user enters a message through the command-line interface.
2. The input is passed to the chatbot module.
3. The chat prompt template combines the system instructions, previous conversation history, and current user message.
4. LangChain sends the prepared prompt to Google Gemini.
5. Gemini generates a response.
6. The conversation history is maintained for subsequent interactions within the same session.
7. The response is displayed to the user.

## 6. Key Features

### Conversational AI
Uses Google Gemini to generate responses to user questions and messages.

### Prompt Engineering
Uses `ChatPromptTemplate` to define system instructions and structure the conversation.

### Conversation Memory
Uses `RunnableWithMessageHistory` and `InMemoryChatMessageHistory` to maintain previous messages within a session.

### Session Management
Each conversation has a unique session ID. Separate sessions maintain separate conversation histories.

### New Conversation
Users can enter `new` to start a fresh conversation with a new session ID.

### Error Handling
Validates user input and handles configuration or API errors.

## 7. Installation and Setup

### Prerequisites

- Python 3.9 or later
- Google Gemini API key
- VS Code or another Python editor

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd set1_langchain_chatbot
```

### Step 2: Create and Activate a Virtual Environment

```bash
python -m venv venv
```

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API Key

Get a Google Gemini API key from:

https://aistudio.google.com/apikey

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
MODEL_NAME=gemini-3.5-flash-lite
TEMPERATURE=0.7
```

Replace the placeholder with your actual API key.

**Important:** Do not upload your `.env` file or expose your API key on GitHub.

### Step 5: Run the Application

From the project root directory:

```bash
python -m app.main
```

## 8. Sample Chatbot Interaction

```text
Chatbot initialized successfully!

Type 'exit' to quit.
Type 'new' to start a new conversation!

You: My name is Logeshwari.

AI: Hello Logeshwari! Nice to meet you.
How can I help you today?

You: What is my name?

AI: Your name is Logeshwari.

You: new

Started a new conversation!

You: What is my name?

AI: I don't know your name yet.
Could you please tell me?

You: exit

Goodbye!
```

*The above is an illustrative sample of the expected conversation behavior.*

## 9. Testing

The project uses `pytest` to validate the conversation session management functionality.

Run the tests using:

```bash
python -m pytest -v
```

The tests cover:

1. Session history creation.
2. Reuse of history for the same session ID.
3. Separation of history between different session IDs.

### Test Result

All three session-management tests passed successfully.

## 10. Design Decisions

- **LangChain:** Used to organize the prompt, model, and conversation-history workflow.
- **Google Gemini:** Selected as the language model for generating conversational responses.
- **Modular Structure:** Separates configuration, prompts, chatbot logic, and application execution for easier maintenance.
- **Environment Variables:** Keeps API credentials outside the source code.
- **Session-Based Memory:** Maintains independent conversation histories for different users or sessions.
- **In-Memory Storage:** Keeps the implementation simple for the assignment demonstration.

## 11. Limitations

- Conversation history is stored in memory and is lost when the application stops.
- The chatbot requires an active internet connection and a valid Gemini API key.
- The application currently supports a command-line interface rather than a web interface.

## 12. Future Enhancements

- Add persistent conversation storage using SQLite or another database.
- Develop a web interface using Streamlit.
- Add document-based question answering using Retrieval-Augmented Generation (RAG).
- Support multiple users and persistent sessions.
- Add more automated tests for chatbot responses and error scenarios.

## 13. Conclusion

The project successfully implements a conversational AI chatbot using LangChain and Google Gemini. It demonstrates prompt engineering, LLM integration, conversation history management, session handling, modular Python development, and basic automated testing.

**Assignment:** L1-01 – LangChain-Based Chatbot  
**Status:** Completed