from app.chatbot import get_session_history


def test_session_history_creation():

    session_id = "test_user_001"

    history = get_session_history(session_id)

    assert history is not None


def test_session_history_is_reused():

    session_id = "test_user_002"

    history1 = get_session_history(session_id)
    history2 = get_session_history(session_id)

    assert history1 is history2


def test_separate_sessions():

    history1 = get_session_history("user_101")
    history2 = get_session_history("user_102")

    assert history1 is not history2