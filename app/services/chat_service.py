import json
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from app.models.session import ChatSession
from app.schemas.chat import Message
from typing import List


def save_session(
    db: Session,
    session_id: str,
    messages: List[Message]
) -> None:
    record = db.query(ChatSession).filter(
        ChatSession.session_id == session_id
    ).first()

    now = datetime.now(timezone.utc)
    messages_json = json.dumps([m.model_dump() for m in messages])

    if not record:
        record = ChatSession(
            session_id=session_id,
            messages=messages_json,
            created_at=now,
            updated_at=now
        )
        db.add(record)
    else:
        record.messages = messages_json
        record.updated_at = now

    db.commit()