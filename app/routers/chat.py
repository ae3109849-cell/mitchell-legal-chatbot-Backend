from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.chat import ChatRequest, ChatResponse, Message
from app.services import content_service, chat_service, groq_service

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(
    payload: ChatRequest,
    db: Session = Depends(get_db),
) -> ChatResponse:
    content_record = content_service.get_content(db)

    if not content_record.content.strip():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Bot is not configured yet.",
        )

    reply = groq_service.get_chat_response(
        user_message=payload.message,
        session_history=payload.session_history,
        business_content=content_record.content,
    )

    updated_history = list(payload.session_history) + [
        Message(role="user", content=payload.message),
        Message(role="assistant", content=reply),
    ]

    chat_service.save_session(
        db=db,
        session_id=payload.session_id,
        messages=updated_history,
    )

    return ChatResponse(reply=reply)