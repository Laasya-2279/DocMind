from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import uuid4

from app.core.rag_pipeline import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    session_id: str | None = None
    mode: str | None = "exam"   # exam | interview
    top_k: int | None = 4


@router.post("/chat")
def chat_endpoint(payload: ChatRequest):
    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    session_id = payload.session_id or str(uuid4())

    result = generate_answer(
        query=payload.question,
        session_id=session_id,
        mode=payload.mode or "exam",
        k=payload.top_k or 4
    )

    return {
        "session_id": session_id,
        "mode": payload.mode,
        "answer": result["answer"],
        "sources": result["sources"]
    }
