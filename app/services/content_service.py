from sqlalchemy.orm import Session
from datetime import datetime, timezone
from app.models.content import BusinessContent
from app.schemas.content import ContentResponse


def get_content(db: Session) -> ContentResponse:
    record = db.query(BusinessContent).filter(BusinessContent.id == 1).first()
    if not record:
        return ContentResponse(
            content="",
            last_updated=datetime.now(timezone.utc)
        )
    return ContentResponse(
        content=record.content,
        last_updated=record.last_updated
    )


def update_content(db: Session, new_content: str) -> ContentResponse:
    record = db.query(BusinessContent).filter(BusinessContent.id == 1).first()
    now = datetime.now(timezone.utc)

    if not record:
        record = BusinessContent(id=1, content=new_content, last_updated=now)
        db.add(record)
    else:
        record.content = new_content
        record.last_updated = now

    db.commit()
    db.refresh(record)

    return ContentResponse(
        content=record.content,
        last_updated=record.last_updated
    )