from pydantic import BaseModel
from datetime import datetime


class ContentUpdate(BaseModel):
    content: str


class ContentResponse(BaseModel):
    content: str
    last_updated: datetime

    model_config = {"from_attributes": True}