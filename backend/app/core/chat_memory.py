from collections import defaultdict, deque

# Store last N messages per session
MAX_HISTORY = 5

# session_id -> deque of (role, message)
chat_store = defaultdict(lambda: deque(maxlen=MAX_HISTORY))


def add_message(session_id: str, role: str, message: str):
    chat_store[session_id].append((role, message))


def get_history(session_id: str) -> str:
    """
    Returns formatted chat history for prompt injection
    """
    history = chat_store.get(session_id, [])
    formatted = []

    for role, msg in history:
        formatted.append(f"{role.capitalize()}: {msg}")

    return "\n".join(formatted)
