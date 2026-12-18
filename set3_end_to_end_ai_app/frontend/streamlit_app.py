
import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Intelligent Document Assistant",
    page_icon="📚",
    layout="wide"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None


def check_backend():
    try:
        response = requests.get(
            API_BASE_URL + "/health",
            timeout=5
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def upload_document(uploaded_file):
    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            uploaded_file.type
        )
    }

    try:
        response = requests.post(
            API_BASE_URL + "/upload",
            files=files,
            timeout=180
        )

        if response.status_code == 200:
            return response.json(), None

        return None, response.text

    except requests.RequestException as error:
        return None, str(error)


def ask_question(question):
    try:
        response = requests.post(
            API_BASE_URL + "/chat",
            json={"question": question},
            timeout=120
        )

        if response.status_code == 200:
            return response.json(), None

        return None, response.text

    except requests.RequestException as error:
        return None, str(error)


# Sidebar
with st.sidebar:
    st.title("📚 Document Manager")
    st.write("Upload a PDF or TXT document to begin.")

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "txt"]
    )

    if st.button(
        "Upload and Process",
        disabled=uploaded_file is None,
        use_container_width=True
    ):
        with st.spinner("Uploading and creating embeddings..."):
            result, error = upload_document(uploaded_file)

        if error:
            st.error("Upload failed: " + error)
        else:
            st.success(result["message"])
            st.session_state.uploaded_file_name = result["filename"]
            st.info(
                "Chunks created: " +
                str(result["chunks_created"])
            )

    if st.session_state.uploaded_file_name:
        st.write("Current upload:")
        st.write(st.session_state.uploaded_file_name)

    st.divider()

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Main interface
st.title("🤖 Intelligent Document Assistant")

st.write(
    "Upload your documents and ask questions. "
    "The assistant will answer using the indexed document content."
)

# Backend status
if check_backend():
    st.success("Backend connected")
else:
    st.error(
        "Backend is not running. Start FastAPI before using this application."
    )

st.divider()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    source_text = source["source"]

                    if source.get("page") is not None:
                        source_text += " — Page " + str(source["page"])

                    st.write(source_text)


# Chat input
question = st.chat_input(
    "Ask a question about your uploaded document..."
)

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating an answer..."):
            result, error = ask_question(question)

        if error:
            answer = "Unable to process your question: " + error
            sources = []
            st.error(answer)
        else:
            answer = result["answer"]
            sources = result.get("sources", [])
            st.markdown(answer)

            if sources:
                with st.expander("View sources"):
                    for source in sources:
                        source_text = source["source"]

                        if source.get("page") is not None:
                            source_text += " — Page " + str(source["page"])

                        st.write(source_text)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
