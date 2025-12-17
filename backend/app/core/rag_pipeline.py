from app.core.retriever import retrieve_documents
from app.core.llm import generate_text
from app.core.chat_memory import add_message, get_history
from app.core.prompts import exam_mode_prompt, interview_mode_prompt


def generate_answer(
    query: str,
    session_id: str,
    mode: str = "exam",
    k: int = 4
) -> dict:

    history = get_history(session_id)
    docs = retrieve_documents(query, k=k)

    if not docs:
        return {
            "answer": "I could not find relevant information in your notes.",
            "sources": []
        }

    context = "\n\n".join(
        [f"Source {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)]
    )

    # 🔹 Select prompt based on mode
    if mode == "interview":
        prompt = interview_mode_prompt(context, history, query)
    else:
        prompt = exam_mode_prompt(context, history, query)

    answer = generate_text(prompt)

    add_message(session_id, "user", query)
    add_message(session_id, "assistant", answer)

    return {
        "answer": answer.strip(),
        "sources": [
            f"Page {doc.metadata.get('page', 'N/A')}"
        for doc in docs
        ]
    }
