from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_admin
from app.schemas.content import ContentUpdate, ContentResponse
from app.services import content_service

router = APIRouter(prefix="/api/content", tags=["content"])


@router.get("", response_model=ContentResponse)
def get_content(
    db: Session = Depends(get_db),
    _: str = Depends(get_current_admin),
) -> ContentResponse:
    return content_service.get_content(db)


@router.put("", response_model=ContentResponse)
def update_content(
    payload: ContentUpdate,
    db: Session = Depends(get_db),
    _: str = Depends(get_current_admin),
) -> ContentResponse:
    return content_service.update_content(db, payload.content)